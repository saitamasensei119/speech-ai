#!/usr/bin/env python3
"""
Test script để kiểm tra cấu hình Azure Speech
"""

import os
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk

# Tải biến môi trường
load_dotenv()

def test_azure_config():
    """Test cấu hình Azure Speech"""
    print("🔍 Kiểm tra cấu hình Azure Speech...")

    subscription_key = os.getenv('AZURE_SPEECH_KEY')
    region = os.getenv('AZURE_SPEECH_REGION')

    if not subscription_key:
        print("❌ Thiếu AZURE_SPEECH_KEY trong file .env")
        return False

    if not region:
        print("❌ Thiếu AZURE_SPEECH_REGION trong file .env")
        return False

    print(f"✅ Tìm thấy key: {subscription_key[:10]}...")
    print(f"✅ Region: {region}")

    try:
        # Test tạo speech config
        speech_config = speechsdk.SpeechConfig(subscription=subscription_key, region=region)
        speech_config.speech_recognition_language = "en-US"

        print("✅ Cấu hình Azure Speech hợp lệ!")

        # Test pronunciation config
        pronunciation_config = speechsdk.PronunciationAssessmentConfig(
            reference_text="Hello world",
            grading_system=speechsdk.PronunciationAssessmentGradingSystem.HundredMark,
            granularity=speechsdk.PronunciationAssessmentGranularity.Phoneme,
            enable_miscue=True
        )

        print("✅ Cấu hình Pronunciation Assessment hợp lệ!")
        return True

    except Exception as e:
        print(f"❌ Lỗi cấu hình Azure: {str(e)}")
        return False

if __name__ == "__main__":
    print("="*50)
    print("🧪 AZURE SPEECH CONFIGURATION TEST")
    print("="*50)

    success = test_azure_config()

    if success:
        print("\n🎉 Cấu hình Azure thành công!")
        print("🚀 Bạn có thể chạy 'python main.py' để sử dụng ứng dụng.")
    else:
        print("\n⚠️  Vui lòng kiểm tra cấu hình trong file .env")
        print("   Hướng dẫn: https://portal.azure.com")

    print("="*50)