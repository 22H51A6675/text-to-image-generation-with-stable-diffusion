# Text to Image Generation with Stable Diffusion

Turn a text prompt into a PNG using Stable Diffusion XL through Hugging Face hosted inference. Choose a Streamlit web interface or a Tkinter desktop window. Both use the same Python client in `generator.py`.

## Windows setup

Install Python 3.11 or 3.12 with Tk support. From the project directory, run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:HF_TOKEN = (Get-Credential -UserName 'hf' -Message 'Enter your Hugging Face token in the password field').GetNetworkCredential().Password
```

Use a [Hugging Face token](https://huggingface.co/settings/tokens) with inference access. Keep it out of source control. Prompts go to a remote provider. Model availability, quotas and pricing depend on your account and provider.

## Generate an image

Run one command in the same terminal.

| Interface | Command | Output |
| --- | --- | --- |
| Web | `.\.venv\Scripts\python.exe -m streamlit run app.py` | Download the PNG from the browser |
| Desktop | `.\.venv\Scripts\python.exe tk_app.py` | Save to `generated_image.png` in the working directory, replacing any previous file |

Try “A paper lighthouse on a tiny island at sunrise, watercolor illustration”. The desktop app requests 30 inference steps and guidance scale 7. Its preview is 512 × 512 and the saved file retains the original resolution.

## Offline checks

Run `python -m unittest` to check input validation and inference arguments using a mock client. Live generation requires an internet connection and an available provider for `stabilityai/stable-diffusion-xl-base-1.0`.
