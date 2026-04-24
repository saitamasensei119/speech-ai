#!/usr/bin/env python3
"""
Azure AI Speech Pronunciation Assessment
Ứng dụng đánh giá phát âm tiếng Anh từ ghi âm mic
"""

import os
import time
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
import sounddevice as sd
import soundfile as sf
import numpy as np

# Tải biến môi trường
load_dotenv()

class PronunciationAssessor:
    """Lớp xử lý đánh giá phát âm"""

    def __init__(self):
        """Khởi tạo với cấu hình Azure Speech"""
        self.subscription_key = os.getenv('AZURE_SPEECH_KEY')
        self.region = os.getenv('AZURE_SPEECH_REGION')

        if not self.subscription_key or not self.region:
            raise ValueError("❌ Thiếu cấu hình AZURE_SPEECH_KEY hoặc AZURE_SPEECH_REGION trong file .env")

    def record_audio(self, duration=5, sample_rate=16000):
        """Ghi âm từ mic với thời gian chỉ định"""
        print(f"🎙️ Chuẩn bị ghi âm {duration} giây...")
        print("📝 Hãy đọc rõ ràng: ", end="")

        # Đếm ngược
        for i in range(3, 0, -1):
            print(f"{i}...")
            time.sleep(1)

        print("🎤 Bắt đầu ghi âm!")

        try:
            # Ghi âm
            recording = sd.rec(int(duration * sample_rate),
                             samplerate=sample_rate,
                             channels=1,
                             dtype='float32')
            sd.wait()

            print("✅ Ghi âm hoàn thành!")
            return recording

        except Exception as e:
            print(f"❌ Lỗi ghi âm: {str(e)}")
            return None

    def save_audio_to_wav(self, audio_data, filename, sample_rate=16000):
        """Lưu dữ liệu âm thanh thành file WAV"""
        try:
            sf.write(filename, audio_data, sample_rate)
            return True
        except Exception as e:
            print(f"❌ Lỗi lưu file: {str(e)}")
            return False

    def assess_pronunciation(self, audio_file, reference_text):
        """Đánh giá phát âm từ file âm thanh"""
        try:
            # Cấu hình nhận dạng giọng nói
            speech_config = speechsdk.SpeechConfig(
                subscription=self.subscription_key,
                region=self.region
            )
            speech_config.speech_recognition_language = "en-US"

            # Cấu hình đánh giá phát âm
            pronunciation_config = speechsdk.PronunciationAssessmentConfig(
                reference_text=reference_text,
                grading_system=speechsdk.PronunciationAssessmentGradingSystem.HundredMark,
                granularity=speechsdk.PronunciationAssessmentGranularity.Phoneme,
                enable_miscue=True
            )

            # Tạo cấu hình âm thanh
            audio_config = speechsdk.audio.AudioConfig(filename=audio_file)

            # Tạo bộ nhận dạng giọng nói
            speech_recognizer = speechsdk.SpeechRecognizer(
                speech_config=speech_config,
                audio_config=audio_config
            )

            # Áp dụng cấu hình đánh giá phát âm
            pronunciation_config.apply_to(speech_recognizer)

            print("🔍 Đang phân tích phát âm...")

            # Thực hiện nhận dạng
            result = speech_recognizer.recognize_once()

            return result

        except Exception as e:
            print(f"❌ Lỗi cấu hình nhận dạng: {str(e)}")
            return None

    def display_results(self, result, reference_text):
        """Hiển thị kết quả đánh giá phát âm"""
        if result is None:
            print("❌ Không thể xử lý kết quả.")
            return

        # Xử lý lỗi
        if result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            print(f"❌ Nhận dạng bị hủy: {cancellation_details.reason}")
            if cancellation_details.reason == speechsdk.CancellationReason.Error:
                print(f"💥 Chi tiết lỗi: {cancellation_details.error_details}")
            return

        if result.reason == speechsdk.ResultReason.NoMatch:
            print("❌ Không thể nhận dạng giọng nói trong âm thanh.")
            print("\n💡 Kiểm tra:")
            print("  • Âm thanh có rõ ràng không?")
            print("  • Có nói tiếng Anh không?")
            print(f"  • Văn bản tham chiếu: '{reference_text}'")
            return

        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            print("\n✅ NHẬN DẠNG THÀNH CÔNG!")
            print(f"📝 Văn bản nhận dạng: '{result.text}'")
            print(f"🎯 Văn bản tham chiếu: '{reference_text}'")

            # Lấy kết quả đánh giá phát âm
            pronunciation_result = speechsdk.PronunciationAssessmentResult(result)

            # Hiển thị điểm số tổng thể
            print("\n" + "="*50)
            print("📊 ĐIỂM SỐ TỔNG THỂ")
            print("="*50)
            print(f"  🎯 Độ chính xác: {pronunciation_result.accuracy_score:.1f}/100")
            print(f"  🗣️  Phát âm:     {pronunciation_result.pronunciation_score:.1f}/100")
            print(f"  📝 Hoàn thiện:   {pronunciation_result.completeness_score:.1f}/100")
            print(f"  ⚡ Lưu loát:     {pronunciation_result.fluency_score:.1f}/100")

            # Chi tiết từng từ
            if pronunciation_result.words:
                print("\n" + "="*50)
                print("🔍 CHI TIẾT TỪNG TỪ")
                print("="*50)

                for word in pronunciation_result.words:
                    print(f"\n📝 Từ: '{word.word}' (Độ chính xác: {word.accuracy_score:.1f})")

                    # Hiển thị chi tiết phoneme
                    if word.phonemes:
                        print("   Phonemes:")
                        for phoneme in word.phonemes:
                            status = "✅" if phoneme.accuracy_score >= 80 else "⚠️" if phoneme.accuracy_score >= 60 else "❌"
                            print(f"     {status} {phoneme.phoneme}: {phoneme.accuracy_score:.1f}")

def main():
    """Chức năng chính của ứng dụng"""
    print("="*60)
    print("🎤 AZURE AI SPEECH - ĐÁNH GIÁ PHÁT ÂM")
    print("="*60)

    try:
        assessor = PronunciationAssessor()
    except ValueError as e:
        print(str(e))
        return

    # Nhập câu mẫu
    print("\n📝 NHẬP CÂU MẪU")
    print("-" * 30)
    reference_text = input("Nhập câu mẫu (Enter để dùng mặc định): ").strip()

    if not reference_text:
        reference_text = "Hello world, this is a test."
        print(f"✅ Sử dụng câu mẫu mặc định: '{reference_text}'")

    # Nhập thời gian ghi âm
    try:
        duration = input("Nhập thời gian ghi âm (giây, mặc định 5): ").strip()
        duration = int(duration) if duration else 5
        if duration < 1 or duration > 30:
            print("⚠️ Thời gian ghi âm phải từ 1-30 giây. Sử dụng 5 giây.")
            duration = 5
    except ValueError:
        print("⚠️ Giá trị không hợp lệ. Sử dụng 5 giây.")
        duration = 5

    print(f"\n🎯 Câu mẫu: '{reference_text}'")
    print(f"⏱️  Thời gian ghi âm: {duration} giây")
    print("\n" + "="*60)

    # Ghi âm
    audio_data = assessor.record_audio(duration)

    if audio_data is None:
        print("❌ Không thể ghi âm. Thoát chương trình.")
        return

    # Lưu file tạm thời
    temp_filename = "temp_recording.wav"
    if not assessor.save_audio_to_wav(audio_data, temp_filename):
        print("❌ Không thể lưu file âm thanh. Thoát chương trình.")
        return

    # Đánh giá phát âm
    result = assessor.assess_pronunciation(temp_filename, reference_text)

    # Hiển thị kết quả
    assessor.display_results(result, reference_text)

    # Dọn dẹp file tạm
    try:
        os.remove(temp_filename)
    except:
        pass

    print("\n" + "="*60)
    print("🎉 Hoàn thành! Cảm ơn bạn đã sử dụng ứng dụng.")
    print("="*60)

if __name__ == "__main__":
    main()