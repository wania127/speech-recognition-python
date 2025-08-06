import tkinter as tk
import speech_recognition as sr
import pyttsx3

# Initialize recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# GUI Setup
root = tk.Tk()
root.title("🎤 Voice to Table - By Wania")
root.geometry("700x500")
root.configure(bg="#e6f2ff")  # Light blue background

# Table Setup
rows, cols = 10, 3
boxes = [[tk.Entry(root, width=20, font=("Helvetica", 12), bg="#d0e7ff", fg="#003366", relief="groove", bd=2)
          for j in range(cols)] for i in range(rows)]

for i in range(rows):
    for j in range(cols):
        boxes[i][j].grid(row=i, column=j, padx=10, pady=8)

# Track position
current_row = 0
current_col = 0

# Speak function
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Voice input function
def listen_and_add():
    global current_row, current_col
    with sr.Microphone() as source:
        label.config(text="🎙️ Listening...", fg="#003366")
        try:
            audio = recognizer.listen(source, timeout=5)
            name = recognizer.recognize_google(audio)
            label.config(text=f"✅ You said: {name}", fg="green")
            if name.lower() == "stop":
                speak("Program stopped.")
                root.destroy()
                return
            boxes[current_row][current_col].insert(0, name)
            current_col += 1
            if current_col >= cols:
                current_col = 0
                current_row += 1
                if current_row >= rows:
                    label.config(text="🚫 Table is full!", fg="red")
                    speak("No more space.")
                    return
        except sr.WaitTimeoutError:
            label.config(text="⏱️ Timeout. Try again.", fg="red")
        except sr.UnknownValueError:
            label.config(text="❌ Could not understand. Try again.", fg="red")
        except Exception as e:
            label.config(text=f"⚠️ Error: {str(e)}", fg="red")

# Save to file function
def save_to_file():
    with open("names_list.txt", "w", encoding="utf-8") as file:
        for i in range(rows):
            for j in range(cols):
                name = boxes[i][j].get()
                if name.strip() != "":
                    file.write(name + "\n")
    label.config(text="📁 Names saved to names_list.txt", fg="blue")
    speak("Names saved successfully.")

# Label
label = tk.Label(root, text="Click 'Speak Name' to begin", font=("Helvetica", 14, "bold"), bg="#e6f2ff", fg="#003366")
label.grid(row=rows, column=0, columnspan=cols, pady=15)

# Speak Button
speak_button = tk.Button(root, text="🎤 Speak Name", command=listen_and_add, font=("Helvetica", 14),
                         bg="#4da6ff", fg="white", activebackground="#3399ff", relief="raised", bd=3)
speak_button.grid(row=rows+1, column=0, columnspan=cols, pady=5)

# Save Button
save_button = tk.Button(root, text="💾 Save Names", command=save_to_file, font=("Helvetica", 12),
                        bg="#33cc99", fg="white", activebackground="#2eb88e", relief="raised", bd=3)
save_button.grid(row=rows+2, column=0, columnspan=cols, pady=10)

root.mainloop()
