// The Bistro: Challenge Taiwan - English Edition Setup.
// One self-contained EXE: reads the player's own copy of Wayi's Challenge Taiwan (the CD or a disc image, an installed
// or hard-disk folder, or an extracted download), checks every file against the patch's base list, writes the English
// build into a NEW folder, converts the Indeo movies, and registers shortcuts and an uninstaller (all per user).
// C# 5 (the .NET Framework 4.x csc.exe): no newer syntax.
//
// Command line (testing / scripting):
//   setup.exe /source <path> /target <path> /quiet [/desktop] [/nostartmenu] [/keepmovie] [/log <file>]
//   setup.exe /uninstall [/dir <install folder>] [/quiet] [/log <file>]
// Exit codes: 0 ok, 1 failed, 2 bad arguments.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Text;
using System.Threading;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Microsoft.Win32;

[assembly: AssemblyTitle("The Bistro: Challenge Taiwan - English Edition Setup")]
[assembly: AssemblyProduct("The Bistro: Challenge Taiwan - English Edition")]
[assembly: AssemblyDescription("Installs the English fan translation of The Bistro: Challenge Taiwan from your own copy of the game")]
[assembly: AssemblyCompany("Challenge Taiwan English fan translation")]
[assembly: AssemblyCopyright("Fan translation; game (c) PSD, Wayi")]
[assembly: AssemblyVersion("1.0.0.0")]
[assembly: AssemblyFileVersion("1.0.0.0")]

namespace BistroSetup
{
    public class SetupError : Exception { public SetupError(string m) : base(m) { } }
    public class CancelError : SetupError { public CancelError() : base("Setup was cancelled.") { } }

    public static class App
    {
        public const string Title = "The Bistro: Challenge Taiwan - English Edition Setup";
        public const string Product = "The Bistro: Challenge Taiwan - English Edition";
        public const string ShortName = "Challenge Taiwan";
        public const string Version = "1.0.0";
        // Default install folder: %LOCALAPPDATA%\Programs\<DefaultFolderName>.
        public const string DefaultFolderName = "Challenge Taiwan English";
        public const string SuggestedTarget = @"C:\Games\Challenge Taiwan English";   // offered when the default is unusable
        public const int MaxTargetLength = 150;          // the 2000 ANSI game builds longer paths from it
        public const string GameExe = "bistro.exe";
        public const string UninstallExe = "Uninstall.exe";
        public const string RecordFile = "Uninstall.dat";
        public const string ReadMe = "README.txt";      // player notes, written by tools/tw/release.py (a new file in the patch)
        public const string Manual = "Manual.html";     // player's manual, written by tools/tw/release.py (a new file in the patch)
        public const string RecordHeader = "Challenge Taiwan English Edition install record v1";
        public const string UninstallKey = @"Software\Microsoft\Windows\CurrentVersion\Uninstall\ChallengeTaiwanEnglish";
        public const string PsdKey = @"Software\PSD";
        public const string GameKey = @"Software\PSD\The Bistro: Challenge Taiwan";  // = string 57344 of our bistro.exe
        public const string ShortcutName = "Challenge Taiwan (English).lnk";
        public const string ManualShortcutName = "Challenge Taiwan Manual.lnk";
        public const long MinImageSize = 20000000;       // disc images: the game is about 120 MB

        public static string DefaultTarget
        {
            get
            {
                return Path.Combine(Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                                                 "Programs"), DefaultFolderName);
            }
        }
    }

    // ---------------------------------------------------------------- utilities
    public static class Util
    {
        public static string Hex(byte[] b)
        {
            StringBuilder sb = new StringBuilder(b.Length * 2);
            foreach (byte x in b) sb.Append(x.ToString("x2"));
            return sb.ToString();
        }

        public static byte[] FromHex(string s)
        {
            byte[] b = new byte[s.Length / 2];
            for (int i = 0; i < b.Length; i++) b[i] = (byte)(Nib(s[2 * i]) << 4 | Nib(s[2 * i + 1]));
            return b;
        }

        static int Nib(char c) { return c <= '9' ? c - '0' : (c | 0x20) - 'a' + 10; }

        public static string Sha(byte[] b)
        {
            HashAlgorithm h;
            try { h = new SHA256Cng(); } catch (Exception) { h = SHA256.Create(); }
            using (h) return Hex(h.ComputeHash(b));
        }

        public static string N(long n) { return n.ToString("#,0"); }

        public static string Local(string rel) { return rel.Replace('/', '\\'); }

        public static byte[] ReadAll(Stream s)
        {
            using (MemoryStream m = new MemoryStream()) { s.CopyTo(m); return m.ToArray(); }
        }

        public static bool IsUnder(string path, string dir)
        {
            string p = Path.GetFullPath(path).TrimEnd('\\') + "\\", d = Path.GetFullPath(dir).TrimEnd('\\') + "\\";
            return p.StartsWith(d, StringComparison.OrdinalIgnoreCase);
        }
    }

    // ---------------------------------------------------------------- the patch (challenge-taiwan-english-patch/1)
    public class FileOp
    {
        public string Name, OrigSha, NewSha;
        public int Size;
        public int[][] Copies;
        public List<KeyValuePair<int, byte[]>> Runs;

        public static FileOp From(Dictionary<string, object> d, FileOp f)
        {
            f.Name = (string)d["name"];
            f.OrigSha = d.ContainsKey("orig_sha256") ? d["orig_sha256"] as string : null;
            f.NewSha = (string)d["new_sha256"];
            f.Size = Convert.ToInt32(d["size"]);
            object[] cp = (object[])d["copies"];
            f.Copies = new int[cp.Length][];
            for (int i = 0; i < cp.Length; i++)
            {
                object[] c = (object[])cp[i];
                f.Copies[i] = new int[] { Convert.ToInt32(c[0]), Convert.ToInt32(c[1]), Convert.ToInt32(c[2]) };
            }
            f.Runs = new List<KeyValuePair<int, byte[]>>();
            foreach (object o in (object[])d["runs"])
            {
                object[] r = (object[])o;
                f.Runs.Add(new KeyValuePair<int, byte[]>(Convert.ToInt32(r[0]), Util.FromHex((string)r[1])));
            }
            return f;
        }

        public byte[] Rebuild(byte[] data)
        {
            byte[] buf = new byte[Size];
            foreach (int[] c in Copies) Buffer.BlockCopy(data, c[1], buf, c[0], c[2]);
            foreach (KeyValuePair<int, byte[]> r in Runs) Buffer.BlockCopy(r.Value, 0, buf, r.Key, r.Value.Length);
            return buf;
        }
    }

    public class BaseFile
    {
        public string Path, Sha;
        public long Size;
        public string Upper { get { return Path.Substring(Path.LastIndexOf('/') + 1).ToUpperInvariant(); } }
    }

    // One accepted original bistro.exe (preferred first: Wayi's v1.05 update, then the disc's v1.0) and the FileOp that
    // turns it into the English bistro.exe.
    public class ExeVariant
    {
        public string Version, Sha;
        public long Size;
        public FileOp File;
    }

    public class MovieInfo
    {
        public string Path;
        public int Frames;      // 0 = not checked
        public int Keep;        // > 0: keep only this many frames (sound cut to match, faded out)
    }

    public class PatchData
    {
        public string Label;
        public List<BaseFile> Base = new List<BaseFile>();          // data files (without bistro.exe)
        public List<ExeVariant> Exe = new List<ExeVariant>();
        public Dictionary<string, FileOp> Files = new Dictionary<string, FileOp>(StringComparer.OrdinalIgnoreCase);
        public List<MovieInfo> Movies = new List<MovieInfo>();
        public long TotalSize;

        public static PatchData Load()
        {
            Stream s = Assembly.GetExecutingAssembly().GetManifestResourceStream("patch.json.gz");
            if (s == null) throw new SetupError("this Setup has no patch inside (build it with tools/tw/release.py)");
            string json;
            using (GZipStream gz = new GZipStream(s, CompressionMode.Decompress))
                json = Encoding.UTF8.GetString(Util.ReadAll(gz));
            JavaScriptSerializer js = new JavaScriptSerializer { MaxJsonLength = int.MaxValue };
            Dictionary<string, object> d = (Dictionary<string, object>)js.DeserializeObject(json);
            if ((string)d["format"] != "challenge-taiwan-english-patch/1") throw new SetupError("unknown patch format");
            PatchData p = new PatchData();
            p.Label = d["label"] as string;
            foreach (object o in (object[])d["base"])
            {
                object[] r = (object[])o;
                p.Base.Add(new BaseFile { Path = (string)r[0], Size = Convert.ToInt64(r[1]), Sha = (string)r[2] });
            }
            foreach (object o in (object[])d["exe"])
            {
                Dictionary<string, object> e = (Dictionary<string, object>)o;
                p.Exe.Add(new ExeVariant { Version = (string)e["version"], Size = Convert.ToInt64(e["size"]), Sha = (string)e["sha256"],
                                           File = FileOp.From((Dictionary<string, object>)e["file"], new FileOp()) });
            }
            foreach (object o in (object[])d["files"])
            {
                FileOp f = FileOp.From((Dictionary<string, object>)o, new FileOp());
                p.Files[f.Name] = f;
            }
            foreach (object o in (object[])d["movies"])
            {
                Dictionary<string, object> m = (Dictionary<string, object>)o;
                p.Movies.Add(new MovieInfo { Path = (string)m["path"], Frames = m["frames"] == null ? 0 : Convert.ToInt32(m["frames"]),
                                             Keep = m.ContainsKey("keep") && m["keep"] != null ? Convert.ToInt32(m["keep"]) : 0 });
            }
            foreach (BaseFile b in p.Base)
            {
                FileOp f;
                p.TotalSize += p.Files.TryGetValue(b.Path, out f) ? f.Size : b.Size;
            }
            p.TotalSize += p.Exe[0].File.Size;
            foreach (FileOp f in p.Files.Values) if (f.OrigSha == null) p.TotalSize += f.Size;
            return p;
        }

        public BaseFile Find(string path)
        {
            foreach (BaseFile b in Base) if (string.Equals(b.Path, path, StringComparison.OrdinalIgnoreCase)) return b;
            return null;
        }
    }

    // ---------------------------------------------------------------- disc images (ISO 9660)
    // Reads a CD image: plain .iso (2048-byte sectors) or a raw 2352-byte image (.img of CloneCD, .bin of BIN/CUE;
    // MODE1 or MODE2/form 1). Uses the Joliet volume when there is one (the primary volume changes '-' in names to
    // '_'). Read-only.
    public class IsoImage : IDisposable
    {
        public string FilePath;
        FileStream fs;
        int sector, offset;      // bytes per sector and user-data offset in it
        public List<IsoEntry> Entries = new List<IsoEntry>();

        public void Dispose() { if (fs != null) fs.Dispose(); fs = null; }

        public static IsoImage Open(string path)
        {
            FileStream f;
            try { f = File.OpenRead(path); } catch (Exception) { return null; }
            int[][] layouts = { new[] { 2048, 0 }, new[] { 2352, 16 }, new[] { 2352, 24 } };
            try
            {
                foreach (int[] l in layouts)
                {
                    byte[] b = new byte[7];
                    long pos = 16L * l[0] + l[1];
                    if (f.Length < pos + 7) continue;
                    f.Position = pos; f.Read(b, 0, 7);
                    if (b[0] == 1 && Encoding.ASCII.GetString(b, 1, 5) == "CD001")
                    {
                        IsoImage im = new IsoImage { FilePath = path, fs = f, sector = l[0], offset = l[1] };
                        im.ReadTree();
                        return im;
                    }
                }
            }
            catch (Exception) { }
            f.Dispose();
            return null;
        }

        public byte[] Read(long lba, long length)
        {
            byte[] outb = new byte[length];
            long done = 0;
            lock (this)
                while (done < length)
                {
                    fs.Position = lba * sector + offset;
                    int n = (int)Math.Min(2048, length - done);
                    int got = fs.Read(outb, (int)done, n);
                    if (got != n) throw new IOException("disc image ends early: " + Path.GetFileName(FilePath));
                    done += n; lba++;
                }
            return outb;
        }

        Encoding enc = Encoding.ASCII;

        void ReadTree()
        {
            byte[] vd = Read(16, 2048);
            for (int n = 17; n < 40; n++)        // prefer the Joliet volume: the primary one turns '-' into '_'
            {
                byte[] d = Read(n, 2048);
                if (d[0] == 255) break;
                if (d[0] == 2 && d[88] == '%' && d[89] == '/' && (d[90] == '@' || d[90] == 'C' || d[90] == 'E'))
                {
                    vd = d;
                    enc = Encoding.BigEndianUnicode;
                    break;
                }
            }
            Walk(BitConverter.ToUInt32(vd, 158), BitConverter.ToUInt32(vd, 166), "", 0);
        }

        void Walk(long lba, long len, string prefix, int depth)
        {
            if (depth > 8) return;
            byte[] d = Read(lba, len);
            int p = 0;
            while (p < d.Length)
            {
                int l = d[p];
                if (l == 0) { p = (p / 2048 + 1) * 2048; continue; }
                if (p + 33 > d.Length) break;
                long elba = BitConverter.ToUInt32(d, p + 2), esize = BitConverter.ToUInt32(d, p + 10);
                int flags = d[p + 25], nl = d[p + 32];
                if (nl == 1 && d[p + 33] <= 1) { p += l; continue; }
                string name = enc.GetString(d, p + 33, nl);
                p += l;
                int semi = name.IndexOf(';');
                if (semi >= 0) name = name.Substring(0, semi);
                if (name.EndsWith(".")) name = name.Substring(0, name.Length - 1);
                if ((flags & 2) != 0) Walk(elba, esize, prefix + name + "/", depth + 1);
                else Entries.Add(new IsoEntry { Image = this, Path = prefix + name, Lba = elba, Length = esize });
            }
        }
    }

    public class IsoEntry
    {
        public IsoImage Image;
        public string Path;
        public long Lba, Length;
    }

    // ---------------------------------------------------------------- the player's copy
    public abstract class Item
    {
        public string Where;          // for messages
        public long Size;
        public abstract byte[] Read();
    }

    public class DiskItem : Item
    {
        public string FilePath;
        public override byte[] Read() { return File.ReadAllBytes(FilePath); }
    }

    public class IsoItem : Item
    {
        public IsoEntry Entry;
        public override byte[] Read() { return Entry.Image.Read(Entry.Lba, Entry.Length); }
    }

    // Finds and checks every base file in whatever the player pointed at (a folder searched recursively, a disc image,
    // or bistro.exe of an installed copy). Files are matched by name and accepted only by size + SHA-256.
    public class SourceSet : IDisposable
    {
        public Dictionary<string, Item> Found = new Dictionary<string, Item>(StringComparer.OrdinalIgnoreCase);
        public ExeVariant Exe;                                 // the player's bistro.exe version
        public List<string> Problems = new List<string>();
        public List<string> Notes = new List<string>();
        public List<string> Roots = new List<string>();      // folders/files we read from (never written to)
        public bool Complete;
        public string Summary;
        readonly List<IsoImage> images = new List<IsoImage>();
        readonly List<string> gameFolders = new List<string>();
        static readonly string[] ImageExts = { ".iso", ".img", ".bin" };

        public void Dispose() { foreach (IsoImage z in images) z.Dispose(); images.Clear(); }

        public static bool LooksLikeImage(string path)
        {
            try
            {
                if (Array.IndexOf(ImageExts, Path.GetExtension(path).ToLowerInvariant()) < 0) return false;
                if (new FileInfo(path).Length < App.MinImageSize) return false;
                using (IsoImage im = IsoImage.Open(path))
                    return im != null && im.Entries.Exists(delegate(IsoEntry e) { return IsGameExeSize(e.Length) && ("/" + e.Path).EndsWith("/" + App.GameExe, StringComparison.OrdinalIgnoreCase); });
            }
            catch (Exception) { return false; }
        }

        static bool IsGameExeSize(long n) { return n == 983040 || n == 978944; }   // Version 1.05 / 1.0

        // A candidate that can't be read (locked, scratched CD) must not stop the scan: another copy may be fine.
        static string TrySha(Item it, HashSet<Item> unreadable)
        {
            if (unreadable.Contains(it)) return null;
            try { return Util.Sha(it.Read()); }
            catch (Exception) { unreadable.Add(it); return null; }
        }

        static IEnumerable<string> Walk(string dir, int depth)
        {
            string[] files, dirs;
            try { files = Directory.GetFiles(dir); dirs = Directory.GetDirectories(dir); }
            catch (Exception) { yield break; }
            foreach (string f in files) yield return f;
            if (depth <= 0) yield break;
            foreach (string d in dirs)
            {
                try { if ((File.GetAttributes(d) & FileAttributes.ReparsePoint) != 0) continue; }
                catch (Exception) { continue; }
                foreach (string f in Walk(d, depth - 1)) yield return f;
            }
        }

        public static SourceSet Scan(string input, PatchData patch, Action<string> status)
        {
            SourceSet s = new SourceSet();
            try { s.DoScan(input, patch, status); }
            catch (Exception) { s.Dispose(); throw; }
            return s;
        }

        void DoScan(string input, PatchData patch, Action<string> status)
        {
            input = Path.GetFullPath(input.Trim().Trim('"'));
            Dictionary<string, List<Item>> cands = new Dictionary<string, List<Item>>();
            HashSet<string> wanted = new HashSet<string>();
            foreach (BaseFile b in patch.Base) wanted.Add(b.Upper);
            string exeUp = App.GameExe.ToUpperInvariant();
            wanted.Add(exeUp);

            List<string> files = new List<string>();
            if (File.Exists(input))
            {
                string ext = Path.GetExtension(input).ToLowerInvariant();
                if (Array.IndexOf(ImageExts, ext) >= 0) files.Add(input);
                else if (Path.GetFileName(input).Equals(App.GameExe, StringComparison.OrdinalIgnoreCase))
                    input = Path.GetDirectoryName(input);
                else if (Array.IndexOf(new[] { ".rar", ".zip", ".7z" }, ext) >= 0)
                    throw new SetupError(Path.GetFileName(input) + " is an archive. Extract it first (for example with 7-Zip), " +
                                         "then choose the extracted folder.");
                else if (ext == ".ccd" || ext == ".cue" || ext == ".sub")
                    throw new SetupError("Choose the image file next to it (the large .img or .bin file), not " + Path.GetFileName(input) + ".");
                else
                    throw new SetupError(Path.GetFileName(input) + " is not a disc image or bistro.exe.\r\n" + Expected());
            }
            if (Directory.Exists(input)) files.AddRange(Walk(input, 12));
            else if (files.Count == 0) throw new SetupError("Not found: " + input);
            Roots.Add(input);

            bool sawPak = false;
            foreach (string f in files)
            {
                string up = Path.GetFileName(f).ToUpperInvariant();
                long len;
                try { len = new FileInfo(f).Length; } catch (Exception) { continue; }
                if (up.EndsWith(".PAK")) sawPak = true;
                if (Array.IndexOf(ImageExts, Path.GetExtension(up).ToLowerInvariant()) >= 0 && len >= App.MinImageSize)
                {
                    status("Reading " + Path.GetFileName(f) + " ...");
                    IsoImage im = IsoImage.Open(f);
                    if (im == null) continue;
                    images.Add(im);
                    foreach (IsoEntry e in im.Entries)
                    {
                        string n = e.Path.Substring(e.Path.LastIndexOf('/') + 1).ToUpperInvariant();
                        if (wanted.Contains(n))
                            Add(cands, n, new IsoItem { Entry = e, Size = e.Length, Where = Path.GetFileName(f) + " > " + e.Path });
                    }
                    continue;
                }
                if (wanted.Contains(up))
                {
                    Add(cands, up, new DiskItem { FilePath = f, Size = len, Where = f });
                    if (up == exeUp) gameFolders.Add(Path.GetDirectoryName(f));
                }
            }
            if (cands.Count == 0)
            {
                if (sawPak)
                    throw new SetupError("This looks like the repacked installer (Setup.exe with disk*.pak files), which Setup " +
                                         "can't read. Use the CD or a disc image, or an installed / hard-disk copy of the game.");
                throw new SetupError("No files of Challenge Taiwan were found in " + input + ".\r\n" + Expected());
            }

            status("Checking the game files ...");
            int bad = 0;
            HashSet<Item> unreadable = new HashSet<Item>();
            foreach (BaseFile b in patch.Base)
            {
                List<Item> list;
                if (!cands.TryGetValue(b.Upper, out list)) continue;
                list.Sort(delegate(Item x, Item y) { return (x is IsoItem ? 1 : 0) - (y is IsoItem ? 1 : 0); });
                foreach (Item it in list)
                {
                    if (it.Size != b.Size) continue;
                    if (TrySha(it, unreadable) == b.Sha) { Found[b.Path] = it; break; }
                }
            }
            // bistro.exe: the best accepted version anywhere in the input (a v1.05 update next to a v1.0 disc wins)
            List<Item> exes;
            if (cands.TryGetValue(exeUp, out exes))
                foreach (ExeVariant v in patch.Exe)
                {
                    foreach (Item it in exes)
                        if (it.Size == v.Size && TrySha(it, unreadable) == v.Sha) { Exe = v; Found[App.GameExe] = it; break; }
                    if (Exe != null) break;
                }
            if (Exe == null)
            {
                bad++;
                Item locked = exes == null ? null : exes.Find(delegate(Item x) { return unreadable.Contains(x); });
                if (exes == null) Problems.Add(App.GameExe + ": missing.");
                else if (locked != null) Problems.Add(App.GameExe + ": couldn't be read (" + locked.Where + ").");
                else
                {
                    bool ours = false;
                    foreach (Item it in exes)
                        foreach (ExeVariant v in patch.Exe) if (it.Size == v.File.Size) ours = true;
                    Problems.Add(App.GameExe + ": found (" + exes[0].Where + "), but it is neither Version 1.05 (" + Util.N(patch.Exe[0].Size) +
                                 " bytes) nor Version 1.0" + (patch.Exe.Count > 1 ? " (" + Util.N(patch.Exe[1].Size) + " bytes)" : "") + ".");
                    if (ours) Notes.Add("This looks like a folder where the English edition is already installed; pick your original copy instead.");
                    else Notes.Add("bistro.exe must be Wayi's unmodified program: Version 1.0 from the CD, or the official Version 1.05 update.");
                }
            }
            foreach (BaseFile b in patch.Base)
            {
                if (Found.ContainsKey(b.Path)) continue;
                bad++;
                if (Problems.Count >= 8) continue;
                List<Item> list;
                if (!cands.TryGetValue(b.Upper, out list))
                    Problems.Add(Util.Local(b.Path) + ": missing.");
                else
                {
                    Item it = list.Find(delegate(Item x) { return unreadable.Contains(x) && x.Size == b.Size; });
                    if (it != null)
                    {
                        Problems.Add(Util.Local(b.Path) + ": couldn't be read (" + it.Where + ").");
                        continue;
                    }
                    it = list[0];
                    Problems.Add(Util.Local(b.Path) + ": found (" + it.Where + "), but it is not the expected file: " +
                                 (it.Size != b.Size ? Util.N(it.Size) + " bytes, expected " + Util.N(b.Size) + " bytes."
                                                    : "same size, different content (SHA-256 should start " + b.Sha.Substring(0, 12) + ")."));
                }
            }
            int total = patch.Base.Count + 1;
            Complete = bad == 0;
            if (Complete)
            {
                List<string> from = new List<string>();
                foreach (Item it in Found.Values)
                {
                    string w;
                    if (it is IsoItem) w = "the disc image " + Path.GetFileName(((IsoItem)it).Entry.Image.FilePath);
                    else
                    {
                        string fp = ((DiskItem)it).FilePath;
                        string g = gameFolders.Find(delegate(string x) { return Util.IsUnder(fp, x); });
                        w = "the game folder " + (g ?? Path.GetDirectoryName(fp));
                    }
                    if (!from.Contains(w)) from.Add(w);
                }
                Summary = "All " + Util.N(total) + " game files found and verified (game Version " + Exe.Version + ")" +
                          (from.Count > 0 && from.Count <= 3 ? ", from " + string.Join(" and ", from.ToArray()) + "." : ".");
                if (Exe != patch.Exe[0])
                    Notes.Add("Your game is Version " + Exe.Version + ". The English edition works with it. Wayi's official Version " +
                              patch.Exe[0].Version + " update (a replacement bistro.exe) fixes sudden money jumps, dirt rising while " +
                              "cleaning and a closing bug at 23:59. To use it, put the update's bistro.exe in a new folder inside the " +
                              "folder you chose (or next to your disc image), choose the outer folder with Folder... and run Setup " +
                              "again (from a CD: copy the CD to a folder on your PC first). Games saved in one version can't be loaded in the other.");
            }
            else
                Summary = Util.N(bad) + " of " + Util.N(total) + " game files are missing or don't match Wayi's Challenge Taiwan" +
                          (bad > Problems.Count ? " (first " + Problems.Count + " listed)" : "") + ".";
        }

        static void Add(Dictionary<string, List<Item>> d, string k, Item it)
        {
            List<Item> l;
            if (!d.TryGetValue(k, out l)) d[k] = l = new List<Item>();
            l.Add(it);
        }

        public static string Expected()
        {
            return "Expected: Wayi's Challenge Taiwan (2000): the CD (or a disc image such as .iso, .img or .bin), an installed or " +
                   "hard-disk copy of the game, or the folder you extracted a download into.";
        }

        // Look for a copy: CD drives, next to Setup, Downloads, Desktop, Documents. Returns a path or null.
        public static string AutoDetect()
        {
            List<string> roots = new List<string>();
            try
            {
                foreach (DriveInfo di in DriveInfo.GetDrives())
                    if (di.DriveType == DriveType.CDRom && di.IsReady && File.Exists(Path.Combine(di.RootDirectory.FullName, @"WAEI\" + App.GameExe)))
                        return Path.Combine(di.RootDirectory.FullName, "WAEI");
            }
            catch (Exception) { }
            try { roots.Add(Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location)); } catch (Exception) { }
            string home = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
            roots.Add(Path.Combine(home, "Downloads"));
            roots.Add(Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory));
            roots.Add(Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments));
            Stopwatch sw = Stopwatch.StartNew();
            string imageHit = null;
            foreach (string r in roots)
            {
                if (string.IsNullOrEmpty(r) || !Directory.Exists(r)) continue;
                foreach (string f in Walk(r, 3))
                {
                    if (sw.ElapsedMilliseconds > 8000) return imageHit;
                    string n = Path.GetFileName(f);
                    long len;
                    try { len = new FileInfo(f).Length; } catch (Exception) { continue; }
                    if (n.Equals(App.GameExe, StringComparison.OrdinalIgnoreCase) && IsGameExeSize(len) &&
                        File.Exists(Path.Combine(Path.GetDirectoryName(f), "Global.bif")))
                        return Path.GetDirectoryName(f);
                    if (imageHit == null && len >= App.MinImageSize && LooksLikeImage(f)) imageHit = f;
                }
            }
            return imageHit;
        }
    }

    // ---------------------------------------------------------------- install / uninstall
    public class Options
    {
        public bool StartMenu = true, Desktop = true, KeepMovie;
    }

    public static class Installer
    {
        public static string CheckTarget(string target, SourceSet src)
        {
            string hint = " Choose another folder, for example " + App.SuggestedTarget + ".";
            if (string.IsNullOrWhiteSpace(target)) return "Choose a folder to install to.";
            string full;
            try
            {
                target = target.Trim();
                full = Path.GetFullPath(target).TrimEnd('\\');
                if (!Path.IsPathRooted(target) || full.StartsWith(@"\\")) return "Choose a folder on a local drive, for example " + App.SuggestedTarget + ".";
            }
            catch (Exception) { return "This is not a valid folder path." + hint; }
            Encoding ansi = Encoding.Default;
            byte[] ab = ansi.GetBytes(full);
            if (ansi.GetString(ab) != full)
                return "This folder path contains characters the 2000 game can't read on this PC (code page " +
                       ansi.CodePage + "), for example from your Windows user name." + hint;
            if (ab.Length > App.MaxTargetLength)
                return "This folder path is too long for the 2000 game (" + ab.Length + " characters; at most " +
                       App.MaxTargetLength + ")." + hint;
            if (full.Length <= 3) return "Don't install into the root of a drive." + hint;
            if (src != null)
                foreach (string r in src.Roots)
                {
                    if (!Directory.Exists(r))
                    {
                        // a disc image: only the file itself must stay apart (it may sit in Downloads next to the target)
                        if (Util.IsUnder(r, full) || string.Equals(r, full, StringComparison.OrdinalIgnoreCase))
                            return "Choose a folder that doesn't contain your disc image (" + r + ").";
                        continue;
                    }
                    string rd = r;
                    if (Util.IsUnder(full, rd) || Util.IsUnder(rd, full))
                        return "Install into a new folder, outside your original copy of the game (" + rd + ").";
                }
            if (File.Exists(full)) return "A file with this name exists." + hint;
            bool empty;
            try { empty = IsMissingOrEmpty(full); }
            catch (Exception) { return "Setup can't open this folder." + hint; }
            if (!empty && !IsOurInstall(full))
                return "This folder is not empty. Choose a new or empty folder, for example " + Path.Combine(full, App.DefaultFolderName) + ".";
            try
            {
                string root = Path.GetPathRoot(full);
                DriveInfo di = new DriveInfo(root);
                if (!di.IsReady) return "Drive " + root + " is not ready.";
                // estimate before the patch is loaded is fine: the game is about 120 MB
                if (di.AvailableFreeSpace < 160L * 1024 * 1024) return "Not enough free space on " + root + " (about 160 MB needed).";
            }
            catch (Exception) { }
            return null;
        }

        // Throws if the folder can't be opened.
        public static bool IsMissingOrEmpty(string dir)
        {
            return !Directory.Exists(dir) || Directory.GetFileSystemEntries(dir).Length == 0;
        }

        // The game version (1.0 / 1.05) of an existing install, or null.
        public static string InstalledGameVersion(string dir)
        {
            if (!IsOurInstall(dir)) return null;
            try
            {
                foreach (string l in File.ReadAllLines(Path.Combine(dir, App.RecordFile)))
                    if (l.StartsWith("game=")) return l.Substring(5);
            }
            catch (Exception) { }
            return null;
        }

        // Null, or why installing this source over the existing install would stop its saved games from loading.
        public static string VersionChange(string dir, SourceSet src)
        {
            string old = InstalledGameVersion(dir);
            if (old == null || src == null || src.Exe == null || old == src.Exe.Version) return null;
            return "This changes the installed game from Version " + old + " to Version " + src.Exe.Version +
                   ". Games saved in Version " + old + " can't be loaded afterwards.";
        }

        static List<string> RecordedFiles(string dir)
        {
            List<string> files = new List<string>();
            foreach (string l in File.ReadAllLines(Path.Combine(dir, App.RecordFile)))
                if (l.StartsWith("file=")) files.Add(l.Substring(5));
            return files;
        }

        // Written before the first game file, so that even an interrupted install can be repaired or removed.
        static void WriteRecord(string target, string gameVersion, List<string> files)
        {
            List<string> lines = new List<string>();
            lines.Add(App.RecordHeader);
            lines.Add("version=" + App.Version);
            lines.Add("game=" + gameVersion);
            foreach (string r in files) lines.Add("file=" + r);
            string rec = Path.Combine(target, App.RecordFile), tmp = rec + ".tmp";
            File.WriteAllLines(tmp, lines.ToArray(), Encoding.UTF8);
            if (File.Exists(rec)) { File.SetAttributes(rec, FileAttributes.Normal); File.Replace(tmp, rec, null); }
            else File.Move(tmp, rec);
        }

        // Windows locks a running program: find out before any file is changed.
        static void CheckNotRunning(string dir)
        {
            string exe = Path.Combine(dir, App.GameExe);
            if (!File.Exists(exe)) return;
            try
            {
                File.SetAttributes(exe, FileAttributes.Normal);
                using (File.Open(exe, FileMode.Open, FileAccess.ReadWrite, FileShare.None)) { }
            }
            catch (Exception ex)
            {
                if (!(ex is IOException || ex is UnauthorizedAccessException)) throw;
                throw new SetupError("The game in " + dir + " is in use. Close the game and try again.");
            }
        }

        static void TryDelete(string f)
        {
            try { if (File.Exists(f)) { File.SetAttributes(f, FileAttributes.Normal); File.Delete(f); } } catch (Exception) { }
        }

        // Temporary names used while a movie is converted and swapped in.
        static string[] MovieTemps(string mv) { return new[] { mv + ".new", mv + ".new.tmp" }; }

        static void SwapMovie(string tmp, string mv)
        {
            string old = mv + ".old";
            TryDelete(old);
            File.Move(mv, old);
            try { File.Move(tmp, mv); }
            catch (Exception) { File.Move(old, mv); throw; }
            TryDelete(old);
        }

        static void TryShortcut(List<string> warnings, string what, Action make)
        {
            try { make(); }
            catch (Exception ex) { warnings.Add("The " + what + " shortcut could not be created (" + ex.Message.TrimEnd('.') + ")."); }
        }

        public static bool IsOurInstall(string dir)
        {
            string rec = Path.Combine(dir, App.RecordFile);
            try { return File.Exists(rec) && File.ReadAllLines(rec)[0] == App.RecordHeader; }
            catch (Exception) { return false; }
        }

        public static string PreviousInstall()
        {
            using (RegistryKey k = Registry.CurrentUser.OpenSubKey(App.UninstallKey))
            {
                string loc = k == null ? null : k.GetValue("InstallLocation") as string;
                return loc != null && IsOurInstall(loc) ? loc : null;
            }
        }

        // Writes everything; on failure (or cancel) removes what a fresh install wrote. Returns warnings.
        public static List<string> Run(PatchData p, SourceSet src, string target, Options o, Action<string> say,
                                       Action<int> progress, Func<bool> cancelled)
        {
            List<string> warnings = new List<string>();
            string err = CheckTarget(target, src);
            if (err != null) throw new SetupError(err);
            target = Path.GetFullPath(target.Trim()).TrimEnd('\\');
            bool fresh = !IsOurInstall(target), hadFolder = Directory.Exists(target);
            string previous = PreviousInstall();
            bool registering = false, hadGameKey = true;
            string change = VersionChange(target, src);
            if (change != null) warnings.Add(change);
            CheckNotRunning(target);
            List<string> written = new List<string>();
            List<string> createdDirs = new List<string>();
            long done = 0;
            try
            {
                if (!Directory.Exists(target)) { Directory.CreateDirectory(target); createdDirs.Add(target); }
                say("Installing the English edition ...");
                List<string> record = new List<string>();
                foreach (BaseFile b in p.Base) record.Add(b.Path);
                record.Add(App.GameExe);
                foreach (FileOp f in p.Files.Values) if (f.OrigSha == null) record.Add(f.Name);
                if (!fresh)
                {
                    // files only an older release installed stay listed, so the uninstaller still removes them
                    HashSet<string> have = new HashSet<string>(record, StringComparer.OrdinalIgnoreCase);
                    foreach (string r in RecordedFiles(target)) if (have.Add(r)) record.Add(r);
                }
                string recPath = Path.Combine(target, App.RecordFile);
                written.Add(recPath + ".tmp");
                written.Add(recPath);
                WriteRecord(target, src.Exe.Version, record);
                string self = Assembly.GetExecutingAssembly().Location;
                string un = Path.Combine(target, App.UninstallExe);
                if (!string.Equals(Path.GetFullPath(self), un, StringComparison.OrdinalIgnoreCase))
                {
                    if (File.Exists(un)) File.SetAttributes(un, FileAttributes.Normal);
                    written.Add(un);
                    File.Copy(self, un, true);
                    File.SetAttributes(un, FileAttributes.Normal);
                }
                foreach (BaseFile b in p.Base)
                {
                    if (cancelled()) throw new CancelError();
                    Item it;
                    if (!src.Found.TryGetValue(b.Path, out it)) throw new SetupError(Util.Local(b.Path) + ": not in your copy.");
                    byte[] data = it.Read();
                    if (Util.Sha(data) != b.Sha) throw new SetupError(Util.Local(b.Path) + " changed while Setup was running (" + it.Where + ").");
                    FileOp f;
                    if (p.Files.TryGetValue(b.Path, out f))
                    {
                        data = f.Rebuild(data);
                        if (Util.Sha(data) != f.NewSha) throw new SetupError(Util.Local(b.Path) + ": the English file came out wrong.");
                    }
                    Write(target, b.Path, data, written, createdDirs);
                    done += data.Length;
                    progress((int)(done * 90 / p.TotalSize));
                }
                {
                    // bistro.exe: the English program, built from the player's version
                    Item it = src.Found[App.GameExe];
                    byte[] data = it.Read();
                    if (Util.Sha(data) != src.Exe.Sha) throw new SetupError(App.GameExe + " changed while Setup was running (" + it.Where + ").");
                    data = src.Exe.File.Rebuild(data);
                    if (Util.Sha(data) != src.Exe.File.NewSha) throw new SetupError(App.GameExe + ": the English file came out wrong.");
                    Write(target, App.GameExe, data, written, createdDirs);
                }
                foreach (FileOp f in p.Files.Values)
                {
                    if (f.OrigSha != null) continue;
                    byte[] data = f.Rebuild(null);
                    if (Util.Sha(data) != f.NewSha) throw new SetupError(f.Name + ": the English file came out wrong.");
                    Write(target, f.Name, data, written, createdDirs);
                }

                HashSet<string> converted = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
                IMovieConverter conv = o.KeepMovie ? null : MovieHook.Create();
                for (int mi = 0; conv != null && mi < p.Movies.Count; mi++)
                {
                    MovieInfo m = p.Movies[mi];
                    if (p.Find(m.Path) == null) continue;
                    if (cancelled()) throw new CancelError();
                    say("Converting the movies so Windows can play them (" + (mi + 1) + " of " + p.Movies.Count + ") ...");
                    string mv = Path.Combine(target, Util.Local(m.Path)), tmp = mv + ".new";
                    int lo = 90 + mi * 8 / p.Movies.Count, span = 8 / Math.Max(1, p.Movies.Count);
                    try
                    {
                        foreach (string t in MovieTemps(mv)) TryDelete(t);
                        conv.Convert(mv, tmp, m.Frames, delegate(int pc)
                        {
                            if (cancelled()) throw new CancelError();
                            progress(lo + Math.Max(0, Math.Min(100, pc)) * span / 100);
                        });
                        string use = tmp;
                        if (m.Keep > 0)
                        {
                            // end the movie early (open.avi: before Wayi's Chinese title card); if that fails, the full
                            // converted movie is still fine to install. The full one stays on disk until the trimmed
                            // one is in place, so a failed swap can always fall back to it.
                            try
                            {
                                BistroEnglish.Video.AviFile a = BistroEnglish.Video.AviFile.Read(tmp);
                                a.Trim(m.Keep, 1500);
                                a.Write(tmp + ".tmp");
                                a = null;
                                use = tmp + ".tmp";
                            }
                            catch (Exception tex)
                            {
                                if (tex is CancelError) throw;
                                TryDelete(tmp + ".tmp");
                                warnings.Add(Path.GetFileName(m.Path) + " was installed in full (" + tex.Message.TrimEnd('.') +
                                             "): the opening movie ends with the original Chinese title.");
                            }
                        }
                        try { SwapMovie(use, mv); }
                        catch (Exception)
                        {
                            if (use == tmp) throw;
                            TryDelete(use);
                            use = tmp;
                            warnings.Add(Path.GetFileName(m.Path) + " was installed in full: the opening movie ends with the " +
                                         "original Chinese title.");
                            SwapMovie(use, mv);
                        }
                        TryDelete(tmp);
                        converted.Add(m.Path);
                    }
                    catch (Exception ex)
                    {
                        foreach (string t in MovieTemps(mv)) TryDelete(t);
                        if (ex is CancelError) throw;
                        warnings.Add(Path.GetFileName(m.Path) + " could not be converted (" + ex.Message + "); the original file was installed, " +
                                     "and the game may stop at that movie.");
                    }
                }

                say("Checking the installed files ...");
                foreach (BaseFile b in p.Base)
                {
                    if (cancelled()) throw new CancelError();
                    if (converted.Contains(b.Path)) continue;
                    FileOp f;
                    string want = p.Files.TryGetValue(b.Path, out f) ? f.NewSha : b.Sha;
                    if (Util.Sha(File.ReadAllBytes(Path.Combine(target, Util.Local(b.Path)))) != want)
                        throw new SetupError(Util.Local(b.Path) + ": the installed file does not match.");
                }
                if (Util.Sha(File.ReadAllBytes(Path.Combine(target, App.GameExe))) != src.Exe.File.NewSha)
                    throw new SetupError(App.GameExe + ": the installed file does not match.");
                progress(98);

                if (cancelled()) throw new CancelError();   // from here on Setup finishes
                say("Registering the uninstaller and creating shortcuts ...");
                using (RegistryKey k = Registry.CurrentUser.OpenSubKey(App.GameKey)) hadGameKey = k != null;
                registering = true;
                GameRegistry();
                RegisterUninstall(target, p.TotalSize);
                // shortcuts are a convenience: if Windows or a security tool blocks one, warn and go on
                string exe = Path.Combine(target, App.GameExe), manual = Path.Combine(target, App.Manual);
                TryShortcut(warnings, "Start menu", delegate
                {
                    if (o.StartMenu) Shortcuts.Create(StartMenuLink(), exe, target);
                    else Shortcuts.Delete(StartMenuLink());
                });
                TryShortcut(warnings, "manual's Start menu", delegate
                {
                    if (o.StartMenu && File.Exists(manual))
                        Shortcuts.Create(ManualLink(), manual, target, App.Product + ": player's manual", null);
                    else Shortcuts.Delete(ManualLink());
                });
                TryShortcut(warnings, "desktop", delegate
                {
                    if (o.Desktop) Shortcuts.Create(DesktopLink(), exe, target);
                    else Shortcuts.Delete(DesktopLink());
                });
                progress(100);
                say("Done.");
                return warnings;
            }
            catch (Exception)
            {
                if (fresh)
                {
                    foreach (string w in written) TryDelete(w);
                    if (registering)
                        try
                        {
                            if (previous != null) RegisterUninstall(previous, p.TotalSize);
                            else Registry.CurrentUser.DeleteSubKeyTree(App.UninstallKey, false);
                            if (!hadGameKey) Registry.CurrentUser.DeleteSubKeyTree(App.GameKey, false);
                        }
                        catch (Exception) { }
                    RemoveEmptyDirs(target, hadFolder);
                }
                throw;
            }
        }

        static void Write(string target, string rel, byte[] data, List<string> written, List<string> dirs)
        {
            string dst = Path.Combine(target, Util.Local(rel));
            string d = Path.GetDirectoryName(dst);
            if (!Directory.Exists(d)) { Directory.CreateDirectory(d); dirs.Add(d); }
            if (File.Exists(dst)) File.SetAttributes(dst, FileAttributes.Normal);
            written.Add(dst);
            try { File.WriteAllBytes(dst, data); }
            catch (Exception ex)
            {
                if (!(ex is IOException || ex is UnauthorizedAccessException)) throw;
                int code = Marshal.GetHRForException(ex) & 0xFFFF;
                bool full = code == 112 || code == 39;    // ERROR_DISK_FULL, ERROR_HANDLE_DISK_FULL
                throw new SetupError(Util.Local(rel) + ": can't write (" + ex.Message.TrimEnd('.') + ")." + (full ? "" : " Is the game running?"));
            }
        }

        public static string StartMenuLink()
        {
            return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Programs), App.ShortcutName);
        }

        public static string ManualLink()
        {
            return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Programs), App.ManualShortcutName);
        }

        public static string DesktopLink()
        {
            return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory), App.ShortcutName);
        }

        // The game's own settings. "time" holds the clock speeds (the values the game itself writes when they are missing,
        // VERIFIED in a test run); "Directory" caches its data folders on first run and would keep pointing at an older
        // install.
        public static void GameRegistry()
        {
            using (RegistryKey k = Registry.CurrentUser.CreateSubKey(App.GameKey + @"\time"))
            {
                k.SetValue("date", 7, RegistryValueKind.DWord);
                string[] t = { "070000 112959 30", "113000 135959 180", "140000 182959 40", "183000 215959 120",
                               "220000 235959 10", "000000 065959 1" };
                for (int i = 0; i < t.Length; i++) k.SetValue("time" + (i + 1), t[i], RegistryValueKind.String);
            }
            Registry.CurrentUser.DeleteSubKeyTree(App.GameKey + @"\Directory", false);
            // first start in full screen (our display patch: 0 window, 1 maximized, 2 full screen); a choice the
            // player has already made is kept, and the game saves the current one when it closes
            using (RegistryKey k = Registry.CurrentUser.CreateSubKey(App.GameKey + @"\Window"))
                if (k.GetValue("Display") == null) k.SetValue("Display", 2, RegistryValueKind.DWord);
        }

        static void RegisterUninstall(string target, long size)
        {
            using (RegistryKey k = Registry.CurrentUser.CreateSubKey(App.UninstallKey))
            {
                string un = Path.Combine(target, App.UninstallExe);
                k.SetValue("DisplayName", App.Product);
                k.SetValue("DisplayVersion", App.Version);
                k.SetValue("Publisher", "Challenge Taiwan English fan translation");
                k.SetValue("InstallLocation", target);
                k.SetValue("DisplayIcon", Path.Combine(target, App.GameExe) + ",0");
                k.SetValue("UninstallString", "\"" + un + "\" /uninstall");
                k.SetValue("QuietUninstallString", "\"" + un + "\" /uninstall /quiet");
                k.SetValue("InstallDate", DateTime.Now.ToString("yyyyMMdd"));
                k.SetValue("EstimatedSize", (int)(size / 1024 + 600), RegistryValueKind.DWord);
                k.SetValue("NoModify", 1, RegistryValueKind.DWord);
                k.SetValue("NoRepair", 1, RegistryValueKind.DWord);
            }
        }

        // Never follows junctions or links: they can lead outside the install.
        public static void RemoveEmptyDirs(string dir, bool keepTop = false)
        {
            try
            {
                if (!Directory.Exists(dir)) return;
                foreach (string d in Directory.GetDirectories(dir))
                    if ((File.GetAttributes(d) & FileAttributes.ReparsePoint) == 0) RemoveEmptyDirs(d);
                if (!keepTop && Directory.GetFileSystemEntries(dir).Length == 0) Directory.Delete(dir);
            }
            catch (Exception) { }
        }

        // Removes our files, shortcuts, registry entries. Files the player made (saves) are kept. Returns a message.
        public static string Uninstall(string dir, Action<string> say)
        {
            dir = Path.GetFullPath(dir).TrimEnd('\\');
            if (!IsOurInstall(dir)) throw new SetupError(dir + " is not an install of " + App.Product + ".");
            List<string> files = RecordedFiles(dir);
            // The shortcuts, settings and Windows Apps entry belong to the newest install: leave them if that is another one.
            string current = PreviousInstall();
            bool mine = current == null || string.Equals(Path.GetFullPath(current).TrimEnd('\\'), dir, StringComparison.OrdinalIgnoreCase);
            CheckNotRunning(dir);
            say("Removing the game files ...");
            foreach (string rel in files)
            {
                string f = Path.Combine(dir, Util.Local(rel));
                if (!Util.IsUnder(f, dir)) continue;
                if (f.EndsWith(".avi", StringComparison.OrdinalIgnoreCase))
                {
                    foreach (string t in MovieTemps(f)) TryDelete(t);    // left by an interrupted install
                    TryDelete(f + ".old");
                }
                if (!File.Exists(f)) continue;
                try { File.SetAttributes(f, FileAttributes.Normal); File.Delete(f); }
                catch (Exception ex)
                {
                    if (!(ex is IOException || ex is UnauthorizedAccessException)) throw;
                    throw new SetupError("Can't remove " + Util.Local(rel) + " (" + ex.Message.TrimEnd('.') + "). Close the game and try again.");
                }
            }
            if (mine)
            {
                foreach (string link in new[] { StartMenuLink(), ManualLink(), DesktopLink() })
                    try { Shortcuts.Delete(link); } catch (Exception) { }
                Registry.CurrentUser.DeleteSubKeyTree(App.GameKey, false);
                bool empty;
                using (RegistryKey psd = Registry.CurrentUser.OpenSubKey(App.PsdKey))
                    empty = psd != null && psd.SubKeyCount == 0 && psd.ValueCount == 0;
                if (empty) Registry.CurrentUser.DeleteSubKey(App.PsdKey, false);
                Registry.CurrentUser.DeleteSubKeyTree(App.UninstallKey, false);
            }
            string un = Path.Combine(dir, App.UninstallExe);
            for (int i = 0; i < 15 && File.Exists(un); i++)     // it may still be closing after starting this copy
            {
                TryDelete(un);
                if (File.Exists(un)) Thread.Sleep(200);
            }
            TryDelete(Path.Combine(dir, App.RecordFile + ".tmp"));
            File.SetAttributes(Path.Combine(dir, App.RecordFile), FileAttributes.Normal);
            File.Delete(Path.Combine(dir, App.RecordFile));     // last: until here the uninstall can be repeated
            RemoveEmptyDirs(dir);
            if (Directory.Exists(dir))
                return App.Product + " was removed. Files you created (such as saved games) were kept in " + dir + ".";
            return App.Product + " was removed.";
        }
    }

    // ---------------------------------------------------------------- shortcuts (IShellLinkW)
    [ComImport, Guid("00021401-0000-0000-C000-000000000046")]
    class ShellLinkCo { }

    [ComImport, InterfaceType(ComInterfaceType.InterfaceIsIUnknown), Guid("000214F9-0000-0000-C000-000000000046")]
    interface IShellLinkW
    {
        void GetPath([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder f, int cch, IntPtr fd, int flags);
        void GetIDList(out IntPtr pidl);
        void SetIDList(IntPtr pidl);
        void GetDescription([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder s, int cch);
        void SetDescription([MarshalAs(UnmanagedType.LPWStr)] string s);
        void GetWorkingDirectory([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder s, int cch);
        void SetWorkingDirectory([MarshalAs(UnmanagedType.LPWStr)] string s);
        void GetArguments([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder s, int cch);
        void SetArguments([MarshalAs(UnmanagedType.LPWStr)] string s);
        void GetHotkey(out short k);
        void SetHotkey(short k);
        void GetShowCmd(out int c);
        void SetShowCmd(int c);
        void GetIconLocation([Out, MarshalAs(UnmanagedType.LPWStr)] StringBuilder s, int cch, out int i);
        void SetIconLocation([MarshalAs(UnmanagedType.LPWStr)] string s, int i);
        void SetRelativePath([MarshalAs(UnmanagedType.LPWStr)] string s, int r);
        void Resolve(IntPtr hwnd, int flags);
        void SetPath([MarshalAs(UnmanagedType.LPWStr)] string s);
    }

    public static class Shortcuts
    {
        public static void Create(string lnk, string exe, string workDir)
        {
            Create(lnk, exe, workDir, "Play The Bistro: Challenge Taiwan in English", exe);
        }

        // icon == null: the target's own icon (for a document, the icon of the program that opens it).
        public static void Create(string lnk, string target, string workDir, string description, string icon)
        {
            IShellLinkW l = (IShellLinkW)new ShellLinkCo();
            l.SetPath(target);
            l.SetWorkingDirectory(workDir);
            l.SetDescription(description);
            if (icon != null) l.SetIconLocation(icon, 0);
            Directory.CreateDirectory(Path.GetDirectoryName(lnk));
            ((System.Runtime.InteropServices.ComTypes.IPersistFile)l).Save(lnk, true);
            Marshal.ReleaseComObject(l);
        }

        public static void Delete(string lnk) { try { if (File.Exists(lnk)) File.Delete(lnk); } catch (Exception) { } }
    }
}
