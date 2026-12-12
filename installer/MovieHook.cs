// Hook for converting the game's movies at install time.
// Info\MOVIE\open.avi and GREAT.AVI are Indeo 5, about.avi is Indeo 3: modern Windows plays neither, and the game
// waits forever on a movie it can't open. Setup installs the original files, then has the converter write a converted
// copy next to each and swaps it in. If the converter throws, the original stays and Setup reports a warning; the
// install itself does not fail.
using System;
using System.IO;
using BistroEnglish.Video;

namespace BistroSetup
{
    public interface IMovieConverter
    {
        // Read the AVI at srcPath and write the converted AVI to dstPath (a new file). progress: 0..100.
        // expectedFrames > 0: the result must have that many video frames. Throw on failure.
        void Convert(string srcPath, string dstPath, int expectedFrames, Action<int> progress);
    }

    public static class MovieHook
    {
        // null = install the original movies unchanged.
        public static IMovieConverter Create()
        {
            return new IndeoToVideo1();
        }
    }

    // Indeo 3 / Indeo 5 -> Microsoft Video 1 (installer/MovieConvert.cs, Indeo3.cs, Indeo5.cs, Video1Enc.cs, AviIO.cs).
    class IndeoToVideo1 : IMovieConverter
    {
        public void Convert(string srcPath, string dstPath, int expectedFrames, Action<int> progress)
        {
            if (!IndeoMovieConverter.NeedsConversion(srcPath)) throw new InvalidDataException("the movie is not Indeo 3 or Indeo 5");
            MovieConvertResult r = IndeoMovieConverter.Convert(srcPath, dstPath, null,
                delegate(int done, int total) { if (total > 0) progress((int)(done * 100L / total)); });
            if ((expectedFrames > 0 && r.VideoFrames != expectedFrames) || IndeoMovieConverter.NeedsConversion(dstPath))
                throw new InvalidDataException("the converted movie has " + r.VideoFrames + " frames, expected " + expectedFrames);
        }
    }
}
