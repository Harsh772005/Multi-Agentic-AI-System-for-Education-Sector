# # # # main.py

# # # import os
# # # from scripts.generate_script_gemini import generate_narrations
# # # from tts.generate_audio_gtts import generate_audio
# # # import dotenv
# # # from scripts.image_search_google import fetch_and_store_images
# # # from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
# # # from scripts.video_generator import generate_all_videos, merge_videos

# # # dotenv.load_dotenv()

# # # if __name__ == "__main__":
# # #     os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# # #     topic = "Artificial Intelligence and Machine Learning"
# # #     subpoints = [
# # #         "What is AIML?",
# # #         "Applications of AIML in Education",
# # #         "Benefits of using AIML for personalized learning"
# # #     ]

# # #     print("🎬 Generating Narration Scripts...")
# # #     narrations = generate_narrations(topic, subpoints)

# # #     print("🔊 Generating Audio from Narrations...")
# # #     generate_audio(narrations)


    
# # #     for i, point in enumerate(subpoints):
# # #         print(f"\n📸 Generating Image Search Prompt for: {point}")
# # #         search_query = generate_image_prompt(topic, point)
# # #         print(f"🔍 Optimized Image Search Query: {search_query}")

# # #         fetch_and_store_images(
# # #             query=search_query,
# # #             topic=topic,
# # #             subpoint_index=i,
# # #             num_images=1
# # #         )
    


# # #     topic_dir = "output/aiml"

# # #     # Step 4.1: Generate individual videos
# # #     video_paths = generate_all_videos(subpoints, topic_dir)

# # #     # Step 4.2: Merge videos
# # #     final_path = f"{topic_dir}/final_aiml_video.mp4"
# # #     merge_videos(video_paths, final_path)

# # #     # for point in subpoints:
# # #     #     fetch_and_store_images(point, topic=topic, subpoint_index=subpoints.index(point), num_images=1)





# # # # main.py

# # # # from scripts.image_search_google import fetch_and_store_images
# # # # # from video_generator import generate_video_with_image_and_script
# # # # from scripts. import generate_script

# # # # topic = "Artificial Intelligence and Machine Learning"
# # # # subpoints = [
# # # #     "What is AIML?",
# # # #     "Applications of AIML in Education",
# # # #     "Benefits of using AIML for personalized learning"
# # # # ]

# # # # for i, subpoint in enumerate(subpoints):
# # # #     print(f"\n🧠 Subpoint: {subpoint}")
    
# # # #     # Step 1: Generate script using Gemini
# # # #     script = generate_script(subpoint)

# # # #     # Step 2: Fetch image related to subpoint using Google API
# # # #     fetch_and_store_images(query=subpoint, topic=topic, subpoint_index=i)

# # # #     # Step 3: Generate video using script + downloaded image
# # # #     generate_video_with_image_and_script(
# # # #         topic=topic,
# # # #         subpoint=subpoint,
# # # #         script=script,
# # # #         subpoint_index=i
# # # #     )







# # # main.py

# # import os
# # from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
# # from tts.generate_audio_gtts import generate_audio
# # from scripts.image_search_google import fetch_and_store_images
# # from scripts.video_generator import generate_all_videos, merge_videos
# # import dotenv

# # dotenv.load_dotenv()
# # os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# # if __name__ == "__main__":
# #     topic = "Artificial Intelligence and Machine Learning"
# #     subpoints = [
# #         "What is AIML?",
# #         "Applications of AIML in Education",
# #         "Benefits of using AIML for personalized learning"
# #     ]

# #     print("🎬 Generating Narration Scripts...")
# #     narrations = generate_narrations(topic, subpoints)

# #     print("🔊 Generating Audio from Narrations...")
# #     generate_audio(narrations, output_dir="output/aiml/audio")

# #     for i, point in enumerate(subpoints):
# #         print(f"\n📸 Generating Image Search Prompt for: {point}")
# #         search_query = generate_image_prompt(topic, point)
# #         print(f"🔍 Optimized Image Search Query: {search_query}")
# #         fetch_and_store_images(
# #             query=search_query,
# #             topic=topic,
# #             subpoint_index=i,
# #             num_images=1
# #         )

# #     topic_dir = "output/aiml"

# #     print("\n🎥 Generating individual video clips...")
# #     video_paths = generate_all_videos(subpoints, topic_dir)

# #     print("🔀 Merging video clips into final video...")
# #     final_path = os.path.join(topic_dir, "final_aiml_video.mp4")
# #     merge_videos(video_paths, final_path)

# #     print(f"\n✅ Done! Final video saved at {final_path}")




# # main.py
# import os
# from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
# from tts.generate_audio_gtts import generate_audio
# from scripts.image_search_google import fetch_and_store_images
# from scripts.video_generator import generate_all_videos, merge_videos
# import dotenv

# dotenv.load_dotenv()
# os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# if __name__ == "__main__":
#     topic = "Artificial Intelligence and Machine Learning"
#     topic_dir = os.path.normpath("output/aiml")
#     os.makedirs(os.path.join(topic_dir, "images"), exist_ok=True)
#     os.makedirs(os.path.join(topic_dir, "audio"), exist_ok=True)

#     subpoints = [
#         "What is AIML?",
#         "Applications of AIML in Education",
#         "Benefits of using AIML for personalized learning"
#     ]

#     print("🎬 Generating Narration Scripts...")
#     narrations = generate_narrations(topic, subpoints)

#     print("🔊 Generating Audio from Narrations...")
#     generate_audio(narrations, output_dir=os.path.join(topic_dir, "audio"))

#     for i, point in enumerate(subpoints):
#         print(f"\n📸 Generating Image Search Prompt for: {point}")
#         search_query = generate_image_prompt(topic, point)
#         print(f"🔍 Optimized Image Search Query: {search_query}")
#         fetch_and_store_images(
#             query=search_query,
#             topic=topic,
#             subpoint_index=i,
#             num_images=1,
#             output_base_dir=os.path.join(topic_dir, "images")
#         )

#     print("\n🎥 Creating video clips...")
#     video_paths = generate_all_videos(subpoints, topic_dir)

#     print("🔀 Merging video clips into final video...")
#     final_path = os.path.join(topic_dir, "final_aiml_video.mp4")
#     merge_videos(video_paths, final_path)

#     print(f"\n✅ Done! Final video saved at {final_path}")



# main.py
import os
import dotenv
from scripts.generate_script_gemini import generate_narrations, generate_image_prompt
from tts.generate_audio_gtts import generate_audio
from scripts.image_search_google import fetch_and_store_images
from scripts.video_generator import generate_all_videos, merge_videos

dotenv.load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

if __name__ == "__main__":
    topic = "Artificial Intelligence and Machine Learning"
    topic_dir = os.path.normpath(os.path.join("output", "aiml"))
    os.makedirs(os.path.join(topic_dir, "audio"), exist_ok=True)
    os.makedirs(os.path.join(topic_dir, "images"), exist_ok=True)

    subpoints = [
        "What is AIML?",
        "Applications of AIML in Education",
        "Benefits of using AIML for personalized learning"
    ]

    print("🎬 Generating Narration Scripts...")
    # narrations = generate_narrations(topic, subpoints)

    print("🔊 Generating Audio from Narrations...")
    # generate_audio(narrations, output_dir=os.path.join(topic_dir, "audio"))

    # for i, point in enumerate(subpoints, start=1):
    #     print(f"\n📸 Generating Image Search Prompt for: {point}")
    #     prompt = generate_image_prompt(topic, point)
    #     print(f"🔍 Query: {prompt}")
    #     fetch_and_store_images(
    #         query=prompt,
    #         topic=topic,
    #         subpoint_index=i,
    #         num_images=1,
    #         output_base_dir=os.path.join(topic_dir, "images")
    #     )

    print("\n🎥 Creating video clips...")
    video_paths = generate_all_videos(subpoints, topic_dir)

    print("🔀 Merging video clips...")
    final_path = os.path.join(topic_dir, "final_aiml_video.mp4")
    merge_videos(video_paths, final_path)

    print(f"\n✅ Done! Video at {final_path}")
