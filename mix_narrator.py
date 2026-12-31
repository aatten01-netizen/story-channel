"""Lay an outside narrator recording over a Short built with meta.line_seconds.
  python3 mix_narrator.py ready/shorts/<name> <recording.mp3>      -> replaces <name>/video.mp4 with the finished video"""
import pathlib
import subprocess
import sys


def secs(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout)


def main(folder, rec):
    d = pathlib.Path(folder)
    bed, out = d / "video.mp4", d / "video-final.mp4"
    if (d / "NARRATED").exists():
        sys.exit("this one already has its narrator")
    if abs(secs(bed) - secs(rec)) > .6:
        sys.exit(f"lengths don't match: video {secs(bed):.1f}s, recording {secs(rec):.1f}s")
    pre = ("[1:a]aresample=48000,highpass=f=60,asplit[v][k];[0:a]aresample=48000,volume=6dB[b];"
           "[b][k]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=250[d];[v][d]amix=inputs=2:duration=longest:normalize=0")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(bed), "-i", str(rec), "-filter_complex", pre + ",ebur128[o]", "-map", "[o]",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    gain = -14 - float(r[r.rindex("I:") + 2:].split()[0])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(bed), "-i", str(rec), "-filter_complex",
                    pre + f",volume={gain:.2f}dB,alimiter=limit=0.84:level=false[o]", "-map", "0:v", "-map", "[o]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(secs(bed)), str(out)], check=True)
    out.replace(bed)
    (d / "NARRATED").write_text("narrator is in\n")
    print("finished", bed)


main(*sys.argv[1:3])
