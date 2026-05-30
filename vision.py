import cv2
import google.generativeai as genai
import PIL.Image
import datetime
import pyttsx3 

engine = pyttsx3.init()
engine.setProperty('rate', 150) 

# 1. THE BRAIN
API_KEY = "YOUR_API_KEY_HERE" # Put your key back here!
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

# 2. THE EYES
cap = cv2.VideoCapture(0)

print("--- SMART CAMERA ACTIVE ---")
print("Press SPACEBAR to analyze | Press 'Q' to quit.")

while True:
    ret, frame = cap.read() 
    if not ret: break

    cv2.imshow('Live Camera Test', frame) 
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break
        
    elif key == 32: # SPACEBAR
        current_time = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        image_filename = f"capture_{current_time}.jpg"
        audio_filename = f"audio_{current_time}.mp3" # NEW: Audio file name!
        
        print(f"\n📸 SNAPSHOT TAKEN! Asking AI... please wait.")
        cv2.imwrite(image_filename, frame)
        img = PIL.Image.open(image_filename)
        
        prompt = """
                 You are a highly intelligent AI vision assistant. 
                 First, briefly describe what is happening in the image. 
                 Second, IF you see any math equations, text to read, or problems to solve, you MUST solve them step-by-step and provide the final answer.
                 """
        try:
            response = model.generate_content([prompt, img])
            ai_text = response.text.strip()
            
            print("\n🤖 AI SAYS:")
            print(ai_text)
            print("-" * 40)
            
            # --- NEW: Save the audio file AND speak it out loud ---
            engine.save_to_file(ai_text, audio_filename)
            engine.say(ai_text)
            engine.runAndWait() 
            
            # --- NEW: Add the audio link to the Logbook ---
            with open("AI_Vision_Logbook.md", "a", encoding="utf-8") as log_file:
                log_file.write(f"### Snapshot Taken: {current_time}\n\n")
                log_file.write(f"![Saved Image]({image_filename})\n\n")
                log_file.write(f"**AI Analysis:** {ai_text}\n\n")
                log_file.write(f"[🔊 Click here to listen to the Audio Description]({audio_filename})\n\n")
                log_file.write("---\n\n")
            
            print(f"✅ Saved image, text, and audio to Logbook!")
            
        except Exception as e:
            print("\n❌ AI Error:", e)

cap.release()
cv2.destroyAllWindows()