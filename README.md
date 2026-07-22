# 🎨 AI Image Generator

An AI-powered web application that generates images from text prompts using **Pollinations AI**. The application is built with **Python** and **Streamlit**, allowing users to generate, view, and save AI-generated images with a simple and interactive interface.

---

## 🚀 Features

- 📝 Generate AI images from text prompts
- 🎨 Clean and responsive Streamlit interface
- 💾 Automatically save generated images locally
- 🖼️ Display generated images instantly
- ⚡ No API key required
- 🆓 Uses the free Pollinations AI image generation service

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pollinations AI
- Requests
- Pillow (PIL)
- urllib.parse

---

## 📂 Project Structure

```
AI_Image_Generator/
│
├── app.py
├── README.md
├── requirements.txt
│
├── generated_images/
│
└── utils/
    ├── image_generator.py
    └── save_image.py
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI_Image_Generator.git
```

Move into the project folder:

```bash
cd AI_Image_Generator
```

---

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate the virtual environment

CMD

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📖 How It Works

1. User enters a text prompt.
2. Streamlit sends the prompt to the image generation function.
3. The application sends a request to Pollinations AI.
4. Pollinations AI generates the image.
5. The generated image is displayed in the application.
6. The image is automatically saved in the `generated_images` folder.

---

## 🧠 Application Workflow

```
User Prompt
      │
      ▼
Streamlit UI
      │
      ▼
generate_image()
      │
      ▼
Pollinations AI API
      │
      ▼
Generated Image
      │
      ▼
Display Image
      │
      ▼
Save Image
```

---

## 📷 Example Prompt

```
A futuristic city at sunset with flying cars
```

```
A lion wearing sunglasses riding a Harley Davidson
```

```
An astronaut playing cricket on Mars
```

---

## 📦 Dependencies

```
streamlit
requests
Pillow
urllib3
```

Generate the requirements file using:

```bash
pip freeze > requirements.txt
```

---

## 📁 Output

All generated images are automatically stored inside:

```
generated_images/
```

Example:

```
generated_images/
│
├── 20260722_203512.png
├── 20260722_203840.png
└── 20260722_204155.png
```

---

## 💡 Future Enhancements

- 🎨 Multiple image styles (Anime, Realistic, Ghibli, Pixar)
- 📐 Image aspect ratio selection
- 📜 Prompt history
- 🖼️ Image gallery
- ⬇️ Download image button
- 🌙 Dark mode
- 🔄 Regenerate image
- 🗂️ Image search
- 💾 Store image metadata in SQLite
- 👤 User authentication

---

## 👨‍💻 Author

**Ruchit Chaudhary**

B.Tech (Artificial Intelligence)

Interested in AI, Machine Learning, Generative AI, LangChain, and Full Stack Development.

---

## 📄 License

This project is developed for educational and learning purposes.
