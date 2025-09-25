# import ffmpeg

# stream = ffmpeg.input('wildfireNews.mp3')
# stream = ffmpeg.output(stream, 'output.mp4')
# ffmpeg.run(stream)


import ffmpeg

ffmpeg_path = r"C:\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe"

stream = ffmpeg.input('sample audio.mp4')
stream = ffmpeg.output(stream, 'output1.mp3')
ffmpeg.run(stream, cmd=ffmpeg_path)
