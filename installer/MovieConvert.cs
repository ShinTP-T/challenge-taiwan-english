/*
 * MovieConvert.cs - converts an Intel Indeo AVI (Indeo 3 IV31/IV32 or Indeo 5 IV50) into a
 * Microsoft Video 1 AVI that stock Windows (msvidc32.dll) can play. Audio and all other chunks are
 * copied unchanged. Part of Bistro English (unofficial fan translation). C# 5, .NET Framework 4.
 *
 * Needs: Indeo3.cs and Indeo5.cs (LGPL-2.1, ports of FFmpeg), Video1Enc.cs, AviIO.cs.
 */
using System;
using System.Diagnostics;
using System.IO;
using System.Text;

namespace BistroEnglish.Video
{
    public sealed class MovieConvertResult
    {
        public string Codec;          // FourCC of the input video ("IV32", "IV50", ...)
        public int VideoFrames;
        public int KeyFrames;
        public int NullFrames;        // empty / null / sync frames (previous picture repeated)
        public long InputBytes;
        public long OutputBytes;
        public TimeSpan Elapsed;
    }

    /// <summary>A decoded YUV 4:1:0 picture source (one of the Indeo decoders).</summary>
    public interface IYuv410Decoder
    {
        /// <summary>Decode one frame; false = no new picture (repeat the previous one).</summary>
        bool Decode(byte[] data, int offset, int length);
        int Width { get; }
        int Height { get; }
        int ChromaWidth { get; }   // visible chroma size: (Width + 3) / 4 x (Height + 3) / 4
        int ChromaHeight { get; }
        int ChromaStride { get; }  // row pitch of U and V (Y pitch = Width)
        byte[] Y { get; }
        byte[] U { get; }
        byte[] V { get; }
    }

    sealed class Indeo3Source : IYuv410Decoder
    {
        readonly Indeo3Decoder d;
        public Indeo3Source(int w, int h) { d = new Indeo3Decoder(w, h); }
        public bool Decode(byte[] data, int offset, int length) { return d.Decode(data, offset, length); }
        public int Width { get { return d.Width; } }
        public int Height { get { return d.Height; } }
        public int ChromaWidth { get { return (d.Width + 3) >> 2; } }
        public int ChromaHeight { get { return (d.Height + 3) >> 2; } }
        public int ChromaStride { get { return d.ChromaWidth; } } // Indeo 3 pads chroma rows to 4
        public byte[] Y { get { return d.Y; } }
        public byte[] U { get { return d.U; } }
        public byte[] V { get { return d.V; } }
    }

    sealed class Indeo5Source : IYuv410Decoder
    {
        readonly Indeo5Decoder d;
        public Indeo5Source(int w, int h) { d = new Indeo5Decoder(w, h); }
        public bool Decode(byte[] data, int offset, int length) { return d.Decode(data, offset, length); }
        public int Width { get { return d.Width; } }
        public int Height { get { return d.Height; } }
        public int ChromaWidth { get { return d.ChromaWidth; } }
        public int ChromaHeight { get { return d.ChromaHeight; } }
        public int ChromaStride { get { return d.ChromaWidth; } }
        public byte[] Y { get { return d.Y; } }
        public byte[] U { get { return d.U; } }
        public byte[] V { get { return d.V; } }
    }

    public static class IndeoMovieConverter
    {
        /// <summary>
        /// True if the AVI's first video stream uses a codec this converter replaces (Indeo 3 IV31/IV32,
        /// Indeo 5 IV50), i.e. the movie still needs converting. False for Video 1 and anything else.
        /// </summary>
        public static bool NeedsConversion(string aviPath)
        {
            return IsSupportedCodec(VideoCodec(aviPath));
        }

        /// <summary>FourCC (biCompression, upper case) of the AVI's first video stream, or null if none.</summary>
        public static string VideoCodec(string aviPath)
        {
            AviFile f = AviFile.Read(aviPath);
            int v = f.FindStream("vids");
            return v >= 0 ? CodecOf(f.Streams[v].Strf) : null;
        }

        /// <summary>True for the input codecs Convert accepts.</summary>
        public static bool IsSupportedCodec(string fourcc)
        {
            return fourcc == "IV31" || fourcc == "IV32" || fourcc == "IV50";
        }

        static string CodecOf(byte[] bih)
        {
            if (bih == null || bih.Length < 20) return null;
            return Encoding.ASCII.GetString(bih, 16, 4).ToUpperInvariant();
        }

        /// <summary>Create the decoder for a supported FourCC (see IsSupportedCodec).</summary>
        public static IYuv410Decoder CreateDecoder(string fourcc, int width, int height)
        {
            if (fourcc == "IV31" || fourcc == "IV32") return new Indeo3Source(width, height);
            if (fourcc == "IV50") return new Indeo5Source(width, height);
            throw new InvalidDataException("unsupported video codec " + (fourcc ?? "(none)"));
        }

        /// <summary>
        /// Convert inPath (Indeo 3 or Indeo 5 AVI) to outPath (Video 1 AVI). The output is written to a temporary
        /// file next to outPath and renamed at the end, so outPath is never left half-written.
        /// progress(frameDone, frameTotal) may be null.
        /// </summary>
        public static MovieConvertResult Convert(string inPath, string outPath, Video1Options options,
                                                 Action<int, int> progress)
        {
            Stopwatch sw = Stopwatch.StartNew();
            MovieConvertResult res = new MovieConvertResult();
            res.InputBytes = new FileInfo(inPath).Length;
            AviFile avi = AviFile.Read(inPath);
            int vs = avi.FindStream("vids");
            if (vs < 0) throw new InvalidDataException("no video stream");
            AviStream vstr = avi.Streams[vs];
            res.Codec = CodecOf(vstr.Strf);
            if (!IsSupportedCodec(res.Codec)) throw new InvalidDataException("video stream is not Indeo 3 or Indeo 5");
            int w = (int)AviFile.RdU32(vstr.Strf, 4), h = Math.Abs((int)AviFile.RdU32(vstr.Strf, 8));

            IYuv410Decoder dec = CreateDecoder(res.Codec, w, h);
            if (dec.Width != w || dec.Height != h) throw new InvalidDataException("unsupported picture size");
            Video1Encoder enc = new Video1Encoder(w, h, options);
            byte[] rgb = new byte[w * h * 3];
            int total = 0;
            foreach (AviChunk c in avi.Chunks) if (c.StreamIndex == vs) total++;

            int done = 0;
            foreach (AviChunk c in avi.Chunks)
            {
                if (c.StreamIndex != vs) continue; // audio etc.: byte-identical
                bool fresh = c.Data.Length > 0 && dec.Decode(c.Data, 0, c.Data.Length);
                if (fresh)
                {
                    if (dec.Width != w || dec.Height != h) throw new InvalidDataException("picture size changed mid-stream");
                    YuvToRgb24(dec, rgb);
                }
                else res.NullFrames++;
                bool key;
                c.Data = enc.EncodeFrame(rgb, false, out key);
                c.IndexFlags = key ? AviFile.AVIIF_KEYFRAME : 0;
                if (key) res.KeyFrames++;
                done++;
                if (progress != null) progress(done, total);
            }
            res.VideoFrames = done;

            // stream header: handler 'msvc' (the Drivers32 key of msvidc32.dll), quality default
            byte[] strh = vstr.Strh;
            Encoding.ASCII.GetBytes("msvc", 0, 4, strh, 4);
            AviFile.WrU32(strh, 40, 0xFFFFFFFF);  // dwQuality
            AviFile.WrU32(strh, 44, 0);           // dwSampleSize
            vstr.Strf = Video1Encoder.MakeBitmapInfoHeader(w, h);
            vstr.Extra.RemoveAll(kv => kv.Key == "strd"); // Indeo codec-private data, if any

            string tmp = outPath + ".tmp";
            avi.Write(tmp);
            if (File.Exists(outPath)) File.Delete(outPath);
            File.Move(tmp, outPath);
            res.OutputBytes = new FileInfo(outPath).Length;
            res.Elapsed = sw.Elapsed;
            return res;
        }

        // ------------------------------------------------------------ colour conversion
        /// <summary>
        /// YUV 4:1:0 (BT.601, limited range) -> top-down packed RGB24 with bilinear chroma
        /// upsampling (chroma sited at the centre of each 4x4 block).
        /// </summary>
        public static void YuvToRgb24(IYuv410Decoder dec, byte[] rgb)
        {
            int w = dec.Width, h = dec.Height, cw = dec.ChromaWidth, ch = dec.ChromaHeight, cs = dec.ChromaStride;
            byte[] Y = dec.Y, U = dec.U, V = dec.V;
            int[] x0 = new int[w], x1 = new int[w], xf = new int[w];
            for (int x = 0; x < w; x++) Weights(x, cw, out x0[x], out x1[x], out xf[x]);
            int[] urow = new int[w], vrow = new int[w];
            for (int y = 0; y < h; y++)
            {
                int y0, y1, yf;
                Weights(y, ch, out y0, out y1, out yf);
                int r0 = y0 * cs, r1 = y1 * cs;
                for (int x = 0; x < w; x++)
                {
                    // 8.8 fixed point weights -> value * 65536
                    int a = x0[x], b = x1[x], fx = xf[x];
                    int ut = U[r0 + a] * (256 - fx) + U[r0 + b] * fx;
                    int ub = U[r1 + a] * (256 - fx) + U[r1 + b] * fx;
                    int vt = V[r0 + a] * (256 - fx) + V[r0 + b] * fx;
                    int vb = V[r1 + a] * (256 - fx) + V[r1 + b] * fx;
                    urow[x] = ut * (256 - yf) + ub * yf;  // U * 65536
                    vrow[x] = vt * (256 - yf) + vb * yf;
                }
                int o = y * w * 3, yo = y * w;
                for (int x = 0; x < w; x++)
                {
                    double yy = 1.164383 * (Y[yo + x] - 16);
                    double u = urow[x] / 65536.0 - 128, v = vrow[x] / 65536.0 - 128;
                    rgb[o++] = Sat(yy + 1.596027 * v);
                    rgb[o++] = Sat(yy - 0.391762 * u - 0.812968 * v);
                    rgb[o++] = Sat(yy + 2.017232 * u);
                }
            }
        }

        static void Weights(int p, int n, out int i0, out int i1, out int f)
        {
            // chroma sample i is centred at luma position 4*i + 1.5
            double c = (p - 1.5) / 4.0;
            int fl = (int)Math.Floor(c);
            f = (int)Math.Round((c - fl) * 256);
            i0 = Math.Max(0, Math.Min(n - 1, fl));
            i1 = Math.Max(0, Math.Min(n - 1, fl + 1));
            if (f == 256) { f = 0; i0 = i1; }
        }

        static byte Sat(double v)
        {
            int i = (int)Math.Round(v);
            return (byte)(i < 0 ? 0 : (i > 255 ? 255 : i));
        }
    }
}
