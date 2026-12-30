import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk
from generator import generate



# --- GUI setup ---
class ImageGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Image Generator")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f0f0")

        # Prompt entry
        self.prompt_label = tk.Label(
            root, text="Enter a prompt:", font=("Arial", 12), bg="#f0f0f0"
        )
        self.prompt_label.pack(pady=(20, 5))

        self.prompt_entry = tk.Entry(root, width=50, font=("Arial", 12))
        self.prompt_entry.pack(pady=5)

        # Generate button
        self.generate_button = tk.Button(
            root, text="Generate Image",
            command=self.generate_image,
            font=("Arial", 12), bg="#4CAF50", fg="white"
        )
        self.generate_button.pack(pady=10)

        # Image display
        self.image_label = tk.Label(root, bg="#f0f0f0")
        self.image_label.pack(pady=10)

        # Save button
        self.save_button = tk.Button(
            root, text="Save Image",
            command=self.save_image,
            font=("Arial", 12), bg="#2196F3", fg="white"
        )
        self.save_button.pack(pady=10)
        self.save_button.config(state="disabled")

        self.generated_image = None

    def generate_image(self):
        prompt = self.prompt_entry.get().strip()
        if not prompt.strip():
            messagebox.showwarning("Input Error", "Please enter a prompt.")
            return

        try:
            self.generated_image = generate(
                prompt,
                guidance_scale=7,
                num_inference_steps=30
            )

            img_resized = self.generated_image.resize((512, 512))
            tk_image = ImageTk.PhotoImage(img_resized)

            self.image_label.configure(image=tk_image)
            self.image_label.image = tk_image
            self.save_button.config(state="normal")

        except Exception:
            messagebox.showerror("Generation Error", "Generation failed. Check HF_TOKEN, network and model access.")

    def save_image(self):
        if self.generated_image:
            self.generated_image.save("generated_image.png")
            messagebox.showinfo("Saved", "Image saved as generated_image.png")


# --- Run the app ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageGeneratorApp(root)
    root.mainloop()
