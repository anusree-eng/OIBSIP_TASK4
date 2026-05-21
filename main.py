import tkinter as tk
from tkinter import scrolledtext
import pyttsx3
import datetime
import webbrowser
import wikipedia

# ---------------- TEXT TO SPEECH ---------------- #

engine = pyttsx3.init()

engine.setProperty('rate', 170)

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)


def speak(text):

    engine.say(text)

    engine.runAndWait()


# ---------------- COMMAND FUNCTION ---------------- #

def process_command():

    command = command_entry.get().lower()

    output_box.insert(tk.END, f"\n🗣 You Typed: {command}\n")

    # ---------------- HELLO ---------------- #

    if "hello" in command:

        response = "Hello! How can I help you today?"

    # ---------------- TIME ---------------- #

    elif "time" in command:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        response = f"The current time is {current_time}"

    # ---------------- DATE ---------------- #

    elif "date" in command:

        current_date = datetime.datetime.now().strftime("%d %B %Y")

        response = f"Today's date is {current_date}"

    # ---------------- OPEN GOOGLE ---------------- #

    elif "open google" in command:

        webbrowser.open("https://www.google.com")

        response = "Opening Google"

    # ---------------- OPEN YOUTUBE ---------------- #

    elif "open youtube" in command:

        webbrowser.open("https://www.youtube.com")

        response = "Opening YouTube"

    # ---------------- WIKIPEDIA SEARCH ---------------- #

    elif "who is" in command or "what is" in command:

        try:

            search_query = command.replace("who is", "").replace("what is", "")

            response = wikipedia.summary(search_query, sentences=2)

        except:

            response = "Sorry, I could not find information."

    # ---------------- EXIT ---------------- #

    elif "exit" in command or "stop" in command:

        response = "Goodbye! Have a nice day."

        output_box.insert(tk.END, f"🤖 Assistant: {response}\n")

        speak(response)

        root.destroy()

        return

    # ---------------- DEFAULT ---------------- #

    else:

        response = "Sorry, I did not understand that command."

    # ---------------- DISPLAY ---------------- #

    output_box.insert(tk.END, f"🤖 Assistant: {response}\n")

    output_box.see(tk.END)

    speak(response)

    command_entry.delete(0, tk.END)


# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()

root.title("Advanced Voice Assistant")
root.geometry("850x700")
root.config(bg="#0F172A")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="🎙 Advanced Voice Assistant",
    font=("Arial", 28, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
)

title.pack(pady=20)

# ---------------- DESCRIPTION ---------------- #

desc = tk.Label(
    root,
    text="Type commands like Hello, Time, Date, Open Google, Open YouTube, Who is..., What is...",
    font=("Arial", 12),
    bg="#0F172A",
    fg="white"
)

desc.pack(pady=10)

# ---------------- COMMAND ENTRY ---------------- #

command_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=40
)

command_entry.pack(pady=20)

# ---------------- BUTTON ---------------- #

start_btn = tk.Button(
    root,
    text="▶ Execute Command",
    font=("Arial", 16, "bold"),
    bg="#0EA5E9",
    fg="white",
    padx=25,
    pady=12,
    command=process_command
)

start_btn.pack(pady=10)

# ---------------- OUTPUT BOX ---------------- #

output_box = scrolledtext.ScrolledText(
    root,
    width=90,
    height=20,
    font=("Arial", 12),
    bg="#1E293B",
    fg="white"
)

output_box.pack(pady=20)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    root,
    text="Developed by Bayana Anusree",
    font=("Arial", 11),
    bg="#0F172A",
    fg="gray"
)

footer.pack(side="bottom", pady=10)

# ---------------- RUN APP ---------------- #

root.mainloop()