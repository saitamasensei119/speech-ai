#!/usr/bin/env python3
"""
Azure AI Speech Pronunciation Assessment - FastAPI Backend
API để đánh giá phát âm tiếng Anh từ file âm thanh
"""

import os
import tempfile
from pydub import AudioSegment
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
import soundfile as sf
import numpy as np

# Tải biến môi trường
load_dotenv()

# Pydantic models cho response
class PhonemeResult(BaseModel):
    phoneme: str
    accuracy_score: float

class WordResult(BaseModel):
    word: str
    accuracy_score: float
    phonemes: List[PhonemeResult]

class PronunciationResult(BaseModel):
    accuracy_score: float
    pronunciation_score: float
    completeness_score: float
    fluency_score: float
    words: List[WordResult]

class AssessmentResponse(BaseModel):
    success: bool
    recognized_text: Optional[str] = None
    reference_text: str
    pronunciation_result: Optional[PronunciationResult] = None
    error: Optional[str] = None

class PronunciationAssessor:
    """Lớp xử lý đánh giá phát âm"""

    def __init__(self):
        """Khởi tạo với cấu hình Azure Speech"""
        self.subscription_key = os.getenv('AZURE_SPEECH_KEY')
        self.region = os.getenv('AZURE_SPEECH_REGION')

        if not self.subscription_key or not self.region:
            raise ValueError("❌ Thiếu cấu hình AZURE_SPEECH_KEY hoặc AZURE_SPEECH_REGION trong file .env")

    def assess_pronunciation(self, audio_file, reference_text):
        """Đánh giá phát âm từ file âm thanh"""
        try:
            # Cấu hình nhận dạng giọng nói
            audio = AudioSegment.from_file(audio_file)
            audio = audio.set_channels(1).set_frame_rate(16000)

            wav_file = audio_file + "_converted.wav"
            audio.export(wav_file, format="wav")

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

            # Thực hiện nhận dạng
            result = speech_recognizer.recognize_once()

            return result

        except Exception as e:
            raise Exception(f"Lỗi cấu hình nhận dạng: {str(e)}")

    def process_result(self, result, reference_text) -> AssessmentResponse:
        """Xử lý kết quả và trả về response chuẩn"""
        if result is None:
            return AssessmentResponse(
                success=False,
                reference_text=reference_text,
                error="Không thể xử lý kết quả"
            )

        # Xử lý lỗi
        if result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            error_msg = f"Nhận dạng bị hủy: {cancellation_details.reason}"
            if cancellation_details.reason == speechsdk.CancellationReason.Error:
                error_msg += f" - {cancellation_details.error_details}"
            return AssessmentResponse(
                success=False,
                reference_text=reference_text,
                error=error_msg
            )

        if result.reason == speechsdk.ResultReason.NoMatch:
            return AssessmentResponse(
                success=False,
                reference_text=reference_text,
                error="Không thể nhận dạng giọng nói trong âm thanh"
            )

        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            # Lấy kết quả đánh giá phát âm
            pronunciation_result_sdk = speechsdk.PronunciationAssessmentResult(result)

            # Chuyển đổi sang Pydantic models
            words = []
            if pronunciation_result_sdk.words:
                for word in pronunciation_result_sdk.words:
                    phonemes = []
                    if word.phonemes:
                        for phoneme in word.phonemes:
                            phonemes.append(PhonemeResult(
                                phoneme=phoneme.phoneme,
                                accuracy_score=round(phoneme.accuracy_score, 1)
                            ))

                    words.append(WordResult(
                        word=word.word,
                        accuracy_score=round(word.accuracy_score, 1),
                        phonemes=phonemes
                    ))

            pronunciation_result = PronunciationResult(
                accuracy_score=round(pronunciation_result_sdk.accuracy_score, 1),
                pronunciation_score=round(pronunciation_result_sdk.pronunciation_score, 1),
                completeness_score=round(pronunciation_result_sdk.completeness_score, 1),
                fluency_score=round(pronunciation_result_sdk.fluency_score, 1),
                words=words
            )

            return AssessmentResponse(
                success=True,
                recognized_text=result.text,
                reference_text=reference_text,
                pronunciation_result=pronunciation_result
            )

        return AssessmentResponse(
            success=False,
            reference_text=reference_text,
            error="Kết quả không xác định"
        )

# Khởi tạo FastAPI app
app = FastAPI(
    title="Azure AI Speech Pronunciation Assessment API",
    description="API để đánh giá phát âm tiếng Anh sử dụng Azure AI Speech",
    version="1.0.0"
)

# Khởi tạo assessor
assessor = PronunciationAssessor()

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Azure AI Speech Pronunciation Assessment API", "status": "running"}

@app.post("/assess", response_model=AssessmentResponse)
async def assess_pronunciation(
    file: UploadFile = File(..., description="File âm thanh WAV/MP3"),
    reference_text: str = Form(..., description="Văn bản tham chiếu để đánh giá")
):
    """
    Đánh giá phát âm từ file âm thanh

    - **file**: File âm thanh (WAV/MP3, 16kHz mono recommended)
    - **reference_text**: Câu văn bản tham chiếu
    """
    try:
        # Validate file type
        if not file.filename.lower().endswith(('.wav', '.mp3', '.ogg')):
            raise HTTPException(
                status_code=400,
                detail="Chỉ hỗ trợ file WAV, MP3, hoặc OGG"
            )

        # Validate reference text
        if not reference_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Văn bản tham chiếu không được để trống"
            )

        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            temp_file.write(await file.read())
            temp_filename = temp_file.name

        try:
            # Assess pronunciation
            result = assessor.assess_pronunciation(temp_filename, reference_text)

            # Process and return result
            response = assessor.process_result(result, reference_text)
            return response

        finally:
            # Clean up temp file
            try:
                os.unlink(temp_filename)
            except:
                pass

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Lỗi xử lý: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)