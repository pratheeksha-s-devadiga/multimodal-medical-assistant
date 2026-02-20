import os
import gradio as gr
from brain_of_the_doctor import encode_image, analyze_image_with_query
from voice_of_the_user import record_audio, transcribe_with_groq
from voice_of_the_doctor import text_to_speech_with_gtts 

system_prompt = """You have to act as a professional doctor, I know you are not but this is for learning purpose.
What's in this image? Do you find anything wrong with it medically?
If you make a differential, suggest some remedies or treatments for them as well.
Do not add any numbers or special characters in your response. Your response should be in one long paragraph.
Also always answer as if you are answering to a real person. Do not say 'In the image I see' but say 'With what I see, I think you have...'
Don't respond as an AI model in markdown, your answer should mimic that of an actual doctor not as an AI bot.
Keep your answer concise (max 3 sentences). No preamble, start your answer right away please."""

def process_inputs(audio_filepath, image_filepath):
    if not audio_filepath and not image_filepath:
        return "⚠️ Please provide both an audio and an image for analysis.", "", None
    elif not audio_filepath:
        return "⚠️ Please record your voice input.", "", None
    elif not image_filepath:
        return "⚠️ Please upload a medical image for diagnosis.", "", None

    speech_to_text_output = transcribe_with_groq(
        GROQ_API_KEY=os.environ.get("GROQ_API_KEY"),
        audio_filepath=audio_filepath,
        stt_model="whisper-large-v3"
    )

    doctor_response = analyze_image_with_query(
        query=system_prompt + " " + speech_to_text_output,
        encoded_image=encode_image(image_filepath),
        model="meta-llama/llama-4-maverick-17b-128e-instruct"
    )

    voice_of_doctor_path = text_to_speech_with_gtts(doctor_response)

    return speech_to_text_output, doctor_response, voice_of_doctor_path


custom_css = """
h1 {
    text-align: center;
    color: #00509E;
    font-size: 32px;
    margin-bottom: 10px;
    font-weight: 800;
}

p.subtitle {
    text-align: center;
    font-size: 16px;
    color: #444;
    margin-bottom: 30px;
}

.wide-textbox textarea, .wrap textarea {
    width: 100%;
    color: #000000 !important;
    background-color: #f8f9fa !important;
    font-size: 16px !important;
    font-weight: 500;
    border-radius: 12px;
    border: 1px solid #ccc;
    padding: 10px;
} 

label, .wrap > label {
    color: #000000 !important;
    font-weight: 600;
    font-size: 15px;
}

.small-audio audio {
    width: 200px;
    border-radius: 10px;
}

.fixed-image img {
    width: 100%;
    height: auto;
    max-width: 450px;
    aspect-ratio: 4 / 3;
    object-fit: contain;
    border-radius: 14px;
    border: 2px solid #ccc;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
}

#submit-btn {
    background: linear-gradient(90deg, #007BFF, #00B4D8);
    color: white;
    border-radius: 10px;
    font-size: 17px;
    padding: 10px 20px;
    border: none;
    font-weight: 600;
    transition: 0.3s;
}
#submit-btn:hover {
    background: linear-gradient(90deg, #00509E, #0077B6);
    transform: scale(1.03);
}

#clear-btn {
    background: linear-gradient(90deg, #FF4B2B, #FF416C);
    color: white;
    border-radius: 10px;
    font-size: 16px;
    padding: 10px 20px;
    border: none;
    font-weight: 600;
    transition: 0.3s;
}
#clear-btn:hover {
    background: linear-gradient(90deg, #D72638, #FF1744);
    transform: scale(1.03);
}

.container-box {
    max-width: 950px;
    margin: auto;
    background-color: #ffffff;
    border-radius: 16px;
    padding: 25px;
    box-shadow: 0 5px 25px rgba(0, 0, 0, 0.1);
    overflow: hidden;
}

.footer-text {
    text-align: center;
    font-size: 16px;
    color: #007BFF;
    font-weight: 500;
    margin-top: 25px;
}

@media (max-width: 768px) {
    .fixed-image img {
        max-width: 100%;
    }
    .wide-textbox textarea {
        max-width: 100%;
    }
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as iface:
    # Header section
    gr.HTML("""
    <div style="
        display: flex; 
        align-items: center; 
        justify-content: center; 
        gap: 12px; 
        background: linear-gradient(135deg, #005C97, #363795); 
        color: white; 
        padding: 15px 25px; 
        border-radius: 14px; 
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3); 
        margin-bottom: 10px;
    ">
        <img src="https://cdn.prod.website-files.com/650e7a8694ef9ab7750913a7/6572cd01ce6573be048f3e8a_file-cQUihMeEB0hABmyqYsxOS9DG.png" 
             alt="AI Doctor Logo" 
             style="width: 70px; height: 70px; border-radius: 85%; border: 2px solid white; box-shadow: 0 0 8px rgba(255,255,255,0.5);">
        <div style="text-align: center;">
            <h1 style="margin: 0; font-size: 30px; font-family: 'Poppins', sans-serif; letter-spacing: 1px; color: white;">
                 AI Doctor - Speak, Show, Heal! 👩🏻‍⚕️🩺
            </h1>
            <p style="margin: 0; font-size: 15px; opacity: 0.9;">Your smart healthcare assistant powered by voice and image intelligence.</p>
        </div>
    </div>
    """)

    gr.HTML("<p class='subtitle' style='color: white;'>Just speak and upload an image - your AI Doctor does the rest!</p>")

    # Main container
    with gr.Group(elem_classes="container-box"):
        with gr.Row():
            with gr.Column(scale=1):
                audio_input = gr.Audio(sources=["microphone"], type="filepath", label="🎙️ Your Voice Input")
                image_input = gr.Image(type="filepath", label="📤 Upload Image", elem_classes="fixed-image")

            with gr.Column(scale=1):
                stt_output = gr.Textbox(label="🗣️ Speech to Text", elem_classes="wide-textbox", lines=2)
                doctor_response_output = gr.Textbox(label="👨‍⚕️ AI Doctor's Response", lines=6, elem_classes="wide-textbox")
                doctor_voice_output = gr.Audio(label="🔊 Doctor's Voice", type="filepath", autoplay=True, elem_classes="small-audio")

        submit_btn = gr.Button("Analyze 🧠", elem_id="submit-btn")
        clear_btn = gr.Button("Clear ❌", elem_id="clear-btn")

        submit_btn.click(
            fn=process_inputs,
            inputs=[audio_input, image_input],
            outputs=[stt_output, doctor_response_output, doctor_voice_output]
        )

        clear_btn.click(
            fn=lambda: ("", "", None, None, None),
            inputs=[],
            outputs=[stt_output, doctor_response_output, doctor_voice_output, audio_input, image_input]
        )

    gr.HTML("""
        <p class='footer-text'>
            💙 Made with care and intelligence by <b>Pratheeksha S Devadiga</b>
        </p>
    """)

iface.launch(debug=True, share=True)
