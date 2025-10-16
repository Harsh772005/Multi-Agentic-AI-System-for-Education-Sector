# # # # import os
# # # # from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip


# # # # def generate_video(image_path, audio_path, output_path, duration=None):
# # # #     audio = AudioFileClip(audio_path)
# # # #     if duration is None:
# # # #         duration = audio.duration

# # # #     image_clip = ImageClip(image_path).set_duration(duration)
# # # #     image_clip = image_clip.set_audio(audio)
# # # #     image_clip = image_clip.resize(height=720)  # optional: resize image for consistency
# # # #     image_clip.write_videofile(output_path, fps=24)

# # # # def generate_all_videos(subpoints, topic_dir):
# # # #     clips = []
# # # #     for i, subpoint in enumerate(subpoints):
# # # #         index = str(i+1).zfill(2)
# # # #         name = subpoint.lower().replace(" ", "_").replace("?", "")
# # # #         image_path = f"{topic_dir}/images/{index}_{name}.jpg"
# # # #         audio_path = f"{topic_dir}/audio/{index}_{name}.mp3"
# # # #         video_path = f"{topic_dir}/videos/{index}_{name}.mp4"

# # # #         generate_video(image_path, audio_path, video_path)
# # # #         clips.append(video_path)

# # # #     return clips

# # # # def merge_videos(video_paths, output_path):
# # # #     video_clips = [VideoFileClip(path) for path in video_paths]
# # # #     final_clip = concatenate_videoclips(video_clips)
# # # #     final_clip.write_videofile(output_path, fps=24)





# # # # from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip
# # # # import os

# # # # def generate_video(image_path, audio_path, output_path, duration=None):
# # # #     audio = AudioFileClip(audio_path)
# # # #     if duration is None:
# # # #         duration = audio.duration

# # # #     image_clip = ImageClip(image_path).set_duration(duration)
# # # #     image_clip = image_clip.set_audio(audio)
# # # #     image_clip = image_clip.resize(height=720)
# # # #     image_clip.write_videofile(output_path, fps=24)

# # # # def generate_all_videos(subpoints, topic_dir):
# # # #     clips = []
# # # #     for i, subpoint in enumerate(subpoints):
# # # #         index = str(i+1).zfill(2)
# # # #         name = subpoint.lower().replace(" ", "_").replace("?", "")
# # # #         image_path = f"{topic_dir}/images/{index}_{name}.jpg"
# # # #         audio_path = f"{topic_dir}/audio/{index}_{name}.mp3"
# # # #         video_path = f"{topic_dir}/videos/{index}_{name}.mp4"

# # # #         generate_video(image_path, audio_path, video_path)
# # # #         clips.append(video_path)

# # # #     return clips

# # # # def merge_videos(video_paths, output_path):
# # # #     video_clips = [VideoFileClip(path) for path in video_paths]
# # # #     final_clip = concatenate_videoclips(video_clips)
# # # #     final_clip.write_videofile(output_path, fps=24)




# # # # scripts/video_generator.py

# # # from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip
# # # import os

# # # def generate_video(image_path, audio_path, output_path, duration=None):
# # #     if not os.path.exists(audio_path):
# # #         raise FileNotFoundError(f"Audio file not found: {audio_path}")
# # #     if not os.path.exists(image_path):
# # #         raise FileNotFoundError(f"Image file not found: {image_path}")

# # #     audio = AudioFileClip(audio_path)
# # #     try:
# # #         if duration is None:
# # #             duration = audio.duration

# # #         image_clip = ImageClip(image_path).set_duration(duration)
# # #         image_clip = image_clip.set_audio(audio).resize(height=720)
# # #         os.makedirs(os.path.dirname(output_path), exist_ok=True)
# # #         image_clip.write_videofile(output_path, fps=24)

# # #     finally:
# # #         audio.close()

# # # def generate_all_videos(subpoints, topic_dir):
# # #     clips = []
# # #     for i, subpoint in enumerate(subpoints):
# # #         idx = str(i+1).zfill(2)
# # #         name = subpoint.lower().replace(" ", "_").replace("?", "")
# # #         image_path = os.path.join(topic_dir, "images", f"{idx}_{name}.jpg")
# # #         audio_path = os.path.join(topic_dir, "audio", f"{idx}_subpoint{i+1}.mp3")
# # #         video_path = os.path.join(topic_dir, "videos", f"{idx}_{name}.mp4")

# # #         generate_video(image_path, audio_path, video_path)
# # #         clips.append(video_path)

# # #     return clips

# # # def merge_videos(video_paths, output_path):
# # #     clips = []
# # #     for path in video_paths:
# # #         if not os.path.exists(path):
# # #             raise FileNotFoundError(f"Video file not found: {path}")
# # #         clips.append(VideoFileClip(path))

# # #     final_clip = concatenate_videoclips(clips)
# # #     os.makedirs(os.path.dirname(output_path), exist_ok=True)
# # #     final_clip.write_videofile(output_path, fps=24)
# # #     for clip in clips:
# # #         clip.close()



# # # scripts/video_generator.py
# # from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip
# # import os

# # def generate_video(image_path, audio_path, output_path, duration=None):
# #     image_path = os.path.normpath(image_path)
# #     audio_path = os.path.normpath(audio_path)
# #     output_path = os.path.normpath(output_path)

# #     if not os.path.isfile(image_path):
# #         raise FileNotFoundError(f"Image file not found: {image_path}")
# #     if not os.path.isfile(audio_path):
# #         raise FileNotFoundError(f"Audio file not found: {audio_path}")

# #     audio = AudioFileClip(audio_path)
# #     try:
# #         if duration is None:
# #             duration = audio.duration
# #         clip = (
# #             ImageClip(image_path)
# #             .set_duration(duration)
# #             .set_audio(audio)
# #             .resize(height=720)
# #         )
# #         os.makedirs(os.path.dirname(output_path), exist_ok=True)
# #         clip.write_videofile(output_path, fps=24)
# #     finally:
# #         audio.close()

# # def generate_all_videos(subpoints, topic_dir):
# #     clips = []
# #     for i, subpoint in enumerate(subpoints, start=1):
# #         idx = str(i).zfill(2)
# #         name = subpoint.lower().replace(" ", "_").replace("?", "")
# #         # use normalized paths
# #         image_path = os.path.normpath(os.path.join(topic_dir, "images", f"{idx}_{name}.jpg"))
# #         audio_path = os.path.normpath(os.path.join(topic_dir, "audio", f"{idx}_subpoint{i}.mp3"))
# #         video_path = os.path.normpath(os.path.join(topic_dir, "videos", f"{idx}_{name}.mp4"))

# #         generate_video(image_path, audio_path, video_path)
# #         clips.append(video_path)
# #     return clips

# # def merge_videos(video_paths, output_path):
# #     paths = [os.path.normpath(p) for p in video_paths]
# #     clips = [VideoFileClip(p) for p in paths]
# #     final = concatenate_videoclips(clips)
# #     os.makedirs(os.path.dirname(output_path), exist_ok=True)
# #     final.write_videofile(output_path, fps=24)
# #     for c in clips:
# #         c.close()





# # scripts/video_generator.py
# from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip
# import os

# def generate_video(image_path, audio_path, output_path, duration=None):
#     image_path = os.path.normpath(image_path)
#     audio_path = os.path.normpath(audio_path)
#     output_path = os.path.normpath(output_path)

#     if not os.path.isfile(image_path):
#         raise FileNotFoundError(f"Image file not found: {image_path}")
#     if not os.path.isfile(audio_path):
#         raise FileNotFoundError(f"Audio file not found: {audio_path}")

#     audio = AudioFileClip(audio_path)
#     try:
#         dur = duration or audio.duration
#         clip = ImageClip(image_path).set_duration(dur).set_audio(audio).resize(height=720)
#         os.makedirs(os.path.dirname(output_path), exist_ok=True)
#         clip.write_videofile(output_path, fps=24)
#     finally:
#         audio.close()

# def generate_all_videos(subpoints, topic_dir):
#     clips = []
#     for i, point in enumerate(subpoints, start=1):
#         idx = str(i).zfill(2)
#         name = point.lower().replace(" ", "_").replace("?", "")
#         img = os.path.join(topic_dir, "images", f"{idx}_{name}.jpg")
#         aud = os.path.join(topic_dir, "audio", f"{idx}_subpoint{i}.mp3")
#         vid = os.path.join(topic_dir, "videos", f"{idx}_{name}.mp4")
#         generate_video(img, aud, vid)
#         clips.append(os.path.normpath(vid))
#     return clips

# def merge_videos(video_paths, output_path):
#     normalized = [os.path.normpath(p) for p in video_paths]
#     clips = [VideoFileClip(p) for p in normalized]
#     final = concatenate_videoclips(clips)
#     os.makedirs(os.path.dirname(output_path), exist_ok=True)
#     final.write_videofile(os.path.normpath(output_path), fps=24)
#     for c in clips:
#         c.close()



# # scripts/video_generator.py
# from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip
# import os

# def generate_video(image_path, audio_path, output_path, duration=None):
#     image_path = os.path.normpath(image_path)
#     audio_path = os.path.normpath(audio_path)
#     output_path = os.path.normpath(output_path)

#     if not os.path.isfile(image_path):
#         raise FileNotFoundError(f"Image file not found: {image_path}")
#     if not os.path.isfile(audio_path):
#         raise FileNotFoundError(f"Audio file not found: {audio_path}")

#     audio = AudioFileClip(audio_path)
#     try:
#         dur = duration or audio.duration
#         clip = (
#             ImageClip(image_path)
#             .with_duration(dur)
#             .with_audio(audio)
#             .resized(height=720)
#         )
#         os.makedirs(os.path.dirname(output_path), exist_ok=True)
#         clip.write_videofile(output_path, fps=24)
#     finally:
#         audio.close()

# def generate_all_videos(subpoints, topic_dir):
#     clips = []
#     for i, point in enumerate(subpoints, start=1):
#         idx = str(i).zfill(2)
#         name = point.lower().replace(" ", "_").replace("?", "")
#         body = os.path.normpath(topic_dir)
#         img = os.path.join(body, "images", f"{idx}_{name}.jpg")
#         aud = os.path.join(body, "audio", f"{idx}_subpoint{i}.mp3")
#         vid = os.path.join(body, "videos", f"{idx}_{name}.mp4")
#         generate_video(img, aud, vid)
#         clips.append(os.path.normpath(vid))
#     return clips

# def merge_videos(video_paths, output_path):
#     normalized = [os.path.normpath(p) for p in video_paths]
#     clips = [VideoFileClip(p) for p in normalized]
#     final = concatenate_videoclips(clips)
#     os.makedirs(os.path.dirname(output_path), exist_ok=True)
#     final.write_videofile(os.path.normpath(output_path), fps=24)
#     for c in clips:
#         c.close()




# scripts/video_generator.py

import os
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips, VideoFileClip

def generate_video(image_path, audio_path, output_path, duration=None):
    image_path = os.path.normpath(image_path)
    audio_path = os.path.normpath(audio_path)
    output_path = os.path.normpath(output_path)

    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")
    if not os.path.isfile(audio_path):
        raise FileNotFoundError(f"Audio not found: {audio_path}")

    audio = AudioFileClip(audio_path)
    try:
        dur = duration or audio.duration
        clip = ImageClip(image_path).with_duration(dur).with_audio(audio)
        # Proper resizing in v2.x
        clip = clip.resized(height=720)

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        clip.write_videofile(output_path, fps=24)

    finally:
        audio.close()

# def generate_all_videos(subpoints, topic_dir):
#     clips = []
#     for i, point in enumerate(subpoints, start=1):
#         idx = str(i).zfill(2)
#         name = point.lower().replace(" ", "_").replace("?", "")
#         img = os.path.join(topic_dir, "images", f"{idx}_{name}.jpg")
#         aud = os.path.join(topic_dir, "audio", f"{idx}_subpoint{i}.mp3")
#         vid = os.path.join(topic_dir, "videos", f"{idx}_{name}.mp4")

#         generate_video(img, aud, vid)
#         clips.append(os.path.normpath(vid))
#     return clips



import os
import glob

def generate_all_videos(subpoints, topic_dir):
    """Generate videos for each subpoint with proper path handling"""
    clips = []
    os.makedirs(os.path.join(topic_dir, "videos"), exist_ok=True)
    
    for i, point in enumerate(subpoints, start=1):
        idx = str(i).zfill(2)
        
        # Look for image in nested directory structure with capital case folder name
        image_pattern = os.path.join(
            topic_dir, 
            "images",
            "Introduction to Python Programming",  # Use proper capitalization
            f"{idx}_Python_*.jpg"
        )
        
        matching_images = glob.glob(image_pattern)
        
        if not matching_images:
            # Try alternative pattern if first one fails
            alt_pattern = os.path.join(topic_dir, "images", "*", f"{idx}_*.jpg")
            matching_images = glob.glob(alt_pattern)
            
            if not matching_images:
                raise FileNotFoundError(
                    f"No image found matching patterns:\n"
                    f"1. {image_pattern}\n"
                    f"2. {alt_pattern}"
                )
        
        img = matching_images[0]  # Use the first matching image
        aud = os.path.join(topic_dir, "audio", f"{idx}_subpoint{i}.mp3")
        vid = os.path.join(topic_dir, "videos", f"clip_{idx}.mp4")

        print(f"\nProcessing video {i}:")
        print(f"Using image: {img}")
        print(f"Using audio: {aud}")
        print(f"Output video: {vid}")

        generate_video(img, aud, vid)
        clips.append(os.path.normpath(vid))
    
    return clips

# def merge_videos(video_paths, output_path):
#     clips = [VideoFileClip(os.path.normpath(p)) for p in video_paths]
#     final = concatenate_videoclips(clips)
#     os.makedirs(os.path.dirname(output_path), exist_ok=True)
#     final.write_videofile(os.path.normpath(output_path), fps=24)
#     for c in clips:
#         c.close()


from moviepy import VideoFileClip, concatenate_videoclips
def merge_videos(video_paths, output_path):


    clips = [VideoFileClip(p) for p in video_paths]
    # Optionally trim end
    # clips = [c.subclip(0, c.duration - (1.0 / c.fps)) for c in clips]

    final = concatenate_videoclips(clips, method="chain")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    final.write_videofile(output_path, fps=24)
    for c in clips:
        c.close()
