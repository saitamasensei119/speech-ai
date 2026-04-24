import streamlit as st
import os
import tempfile
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
from streamlit_webrtc import webrtc_streamer, RTCConfiguration, WebRtcMode, AudioProcessorBase
import numpy as np
import wave

# Tải biến môi trường
load_dotenv()
st.set_page_config(page_title="Đánh giá Phát âm", layout="wide")
st.title("🎤 Đánh giá Phát âm Azure AI Speech")
st.write("Chọn phương thức nhập: Upload tệp WAV hoặc ghi âm từ mic.")

# Kiểm tra cấu hình
subscription_key = os.getenv('AZURE_SPEECH_KEY')
region = os.getenv('AZURE_SPEECH_REGION')

if not subscription_key or not region:
    st.error("❌ Vui lòng cấu hình AZURE_SPEECH_KEY và AZURE_SPEECH_REGION trong tệp .env")
    st.stop()

# Nhập văn bản tham chiếu
st.sidebar.header("⚙️ Cấu hình")
reference_text = st.sidebar.text_area(
    "Nhập văn bản tham chiếu:",
    value="Hello world, this is a test.",
    height=100
)

# Hàm xử lý đánh giá phát âm
def evaluate_pronunciation(audio_file_path, ref_text):
    """Đánh giá phát âm từ tệp âm thanh"""
    try:
        # Cấu hình nhận dạng giọng nói
        speech_config = speechsdk.SpeechConfig(subscription=subscription_key, region=region)
        # Đặt ngôn ngữ mặc định thành tiếng Anh
        speech_config.speech_recognition_language="en-US"

        # Cấu hình đánh giá phát âm
        pronunciation_config = speechsdk.PronunciationAssessmentConfig(
            reference_text=ref_text,
            grading_system=speechsdk.PronunciationAssessmentGradingSystem.HundredMark,
            granularity=speechsdk.PronunciationAssessmentGranularity.Phoneme,
            enable_miscue=True
        )

        # Tạo cấu hình âm thanh
        audio_config = speechsdk.audio.AudioConfig(filename=audio_file_path)

        # Tạo bộ nhận dạng giọng nói
        speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
        # Áp dụng cấu hình đánh giá phát âm
        test = speech_recognizer.recognize_once()
        pronunciation_config.apply_to(speech_recognizer)
        result = speech_recognizer.recognize_once()
        pron_result = speechsdk.PronunciationAssessmentResult(result)
        # Thực hiện nhận dạng

        return {
            "test": test,
            "result": result,
            "pron": pron_result
        }

    except Exception as e:
        st.error(f"❌ Lỗi cấu hình nhận dạng: {str(e)}")
        return None

def display_results(data):
    """Hiển thị kết quả đánh giá"""
    if data is None:
        st.error("❌ Có lỗi xảy ra khi xử lý. Vui lòng kiểm tra cấu hình Azure Speech.")
        return
    test = data["test"]
    result = data["result"]
    pron = data["pron"] 
    # Xử lý các trường hợp lỗi
    if result.reason == speechsdk.ResultReason.Canceled:
        cancellation_details = result.cancellation_details
        st.error(f"❌ Nhận dạng giọng nói bị hủy: {cancellation_details.reason}")
        if cancellation_details.reason == speechsdk.CancellationReason.Error:
            st.error(f"💥 Chi tiết lỗi: {cancellation_details.error_details}")
        return
       
    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        st.success("✅ Nhận dạng thành công!")
        st.subheader("🗣️ Transcript thật (ASR)")
        st.write(result.text)
        st.subheader("🗣️ Transcript thật (ASR)")
        st.write(test.text)

        st.subheader("📌 Reference text")
        st.write(reference_text)
        st.write(f"**Văn bản nhận dạng:** {result.text}")

        # Lấy kết quả đánh giá phát âm
        pronunciation_result = speechsdk.PronunciationAssessmentResult(result)

        # Hiển thị điểm số tổng thể
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Độ chính xác", f"{pron.accuracy_score:.1f}")
        with col2:
            st.metric("Phát âm", f"{pron.pronunciation_score:.1f}")
        with col3:
            st.metric("Hoàn thiện", f"{pron.completeness_score:.1f}")
        with col4:
            st.metric("Lưu loát", f"{pron.fluency_score:.1f}")

        # Chi tiết từng từ và phoneme
        st.subheader("📊 Chi tiết phát âm")
        for word in pronunciation_result.words:
            with st.expander(f"📝 Từ: {word.word} (Độ chính xác: {word.accuracy_score:.1f})"):
                phoneme_data = []
                for phoneme in word.phonemes:
                    phoneme_data.append({
                        "Phoneme": phoneme.phoneme,
                        "Độ chính xác": f"{phoneme.accuracy_score:.1f}"
                    })
                if phoneme_data:
                    st.table(phoneme_data)

    elif result.reason == speechsdk.ResultReason.NoMatch:
        st.error("❌ Không thể nhận dạng giọng nói trong tệp âm thanh.")
        st.info("""
        💡 Kiểm tra:
        - Tệp âm thanh có được mã hóa đúng không (WAV, 16kHz, mono)?
        - Văn bản tham chiếu có đúng với âm thanh không?
        - Tiếng Anh được phát âm rõ ràng trong tệp không?
        """)
# Tab để chọn phương thức
tab1, tab2 = st.tabs(["📁 Upload File", "🎙️ Ghi âm từ Mic"])

# Tab 1: Upload file
with tab1:
    st.subheader("Upload tệp âm thanh WAV")
    uploaded_file = st.file_uploader("Chọn tệp WAV", type=['wav'], key="file_uploader")
    
    if st.button("▶️ Đánh giá Phát âm - Upload", key="btn_upload"):
        if uploaded_file is None:
            st.warning("⚠️ Vui lòng chọn tệp âm thanh trước.")
        else:
            with st.spinner("⏳ Đang xử lý..."):
                # Lưu file tạm thời
                with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as tmp_file:
                    tmp_file.write(uploaded_file.read())
                    audio_file = tmp_file.name

                try:
                    data = evaluate_pronunciation(audio_file, reference_text)
                    display_results(data)
                except Exception as e:
                    st.error(f"💥 Lỗi xảy ra: {str(e)}")
                finally:
                    # Xóa file tạm thời
                    if os.path.exists(audio_file):
                        os.unlink(audio_file)

# Tab 2: Ghi âm từ mic
with tab2:
    st.subheader("🎙️ Ghi âm từ Mic")

    st.markdown("""
    **Hướng dẫn:**
    1. Nhấn **Start**
    2. Cho phép quyền micro
    3. Nói theo văn bản bên trái
    4. Nhấn **Stop**
    5. Bấm **Lưu & Đánh giá**
    """)

    rtc_configuration = RTCConfiguration(
        {"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]}
    )

    # ✅ Processor chuẩn
    class AudioProcessor(AudioProcessorBase):
        def __init__(self):
            self.frames = []
            self.recording = True

        def recv(self, frame):
            if not self.recording:
                return frame
            audio = frame.to_ndarray()

            # stereo -> mono
            if audio.ndim == 2:
                audio = audio.mean(axis=1)

            # float -> int16
            audio = (audio * 32767).astype(np.int16)

            self.frames.append(audio)

            return frame

    webrtc_ctx = webrtc_streamer(
        key="mic",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=rtc_configuration,
        media_stream_constraints={"audio": True, "video": False},
        audio_processor_factory=AudioProcessor,
        async_processing=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        if webrtc_ctx.state.playing:
            st.success("🔴 Đang ghi âm...")
        else:
            st.info("⏸️ Nhấn Start để bắt đầu")

    with col2:
        if st.button("📝 Lưu & Đánh giá"):
            processor = webrtc_ctx.audio_processor

            if not webrtc_ctx.state.playing:
                st.warning("⚠️ Bạn chưa bấm Start")
                st.stop()

        
            processor.recording = False  # Dừng ghi âm

            if processor is None or len(processor.frames) == 0:
                st.error("❌ Không có dữ liệu audio")
                st.info("""
                💡 Kiểm tra:
                - Đã cho phép quyền micro
                - Đã nói vào mic
                - Dùng Chrome
                - Reload lại trang nếu cần
                """)
                st.stop()

            frames = processor.frames.copy()

            st.write(f"📊 Số frames: {len(frames)}")

            with st.spinner("⏳ Đang xử lý audio..."):

                try:
                    audio_data = np.concatenate(frames, axis=0)

                    # ✅ WebRTC thường là 48000 Hz
                    sample_rate = 48000

                    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                        wav_path = tmp.name

                    with wave.open(wav_path, "wb") as wf:
                        wf.setnchannels(1)
                        wf.setsampwidth(2)
                        wf.setframerate(sample_rate)
                        wf.writeframes(audio_data.tobytes())

                    # reset buffer sau khi dùng
                    processor.frames = []
                    processor.recording = True

                    # gửi Azure
                    result = evaluate_pronunciation(wav_path, reference_text)
                    display_results(result)

                    os.unlink(wav_path)

                except Exception as e:
                    st.error(f"💥 Lỗi xử lý audio: {e}")
st.sidebar.markdown("---")
st.sidebar.info(
    """
    ### 💡 Hướng dẫn sử dụng:
    1. **Upload File**: Tải lên tệp WAV đã ghi sẵn
    2. **Ghi âm Mic**: Ghi âm trực tiếp từ micro
    3. Nhập **Văn bản tham chiếu** tùy chỉnh ở sidebar
    4. Xem kết quả chi tiết về phát âm
    """
)