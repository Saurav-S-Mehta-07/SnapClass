# SnapClass

[![GitHub repository](https://img.shields.io/badge/GitHub-SnapClass-181717?logo=github)](https://github.com/Saurav-S-Mehta-07/SnapClass)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Supabase](https://img.shields.io/badge/Database-Supabase-3FCF8E?logo=supabase&logoColor=white)](https://supabase.com/)
[![Computer Vision](https://img.shields.io/badge/AI-Computer%20Vision-0A66C2)](https://github.com/ageitgey/face_recognition_models)
[![Speech Processing](https://img.shields.io/badge/AI-Speech%20Processing-6F42C1)](https://github.com/resemble-ai/Resemblyzer)

> **SnapClass** is a multimodal classroom attendance application that combines face recognition and voice recognition with a Streamlit user interface and Supabase-backed attendance records.

It is designed for teachers who need a practical way to create subjects, enroll students, run attendance from classroom photos or audio, review the result, and save confirmed records. Students can register with a face profile, optionally add a voice profile, join subjects with a code, and review their attendance history.

## Live Demo

- [Open the SnapClass demo](https://snapclass-ai-07.streamlit.app/)
- [View the GitHub repository](https://github.com/Saurav-S-Mehta-07/SnapClass)

## Application Preview

The `Images/` directory contains real captures of the running Streamlit application.

### Landing and portals

<div align="center">
  <img src="Images/snap-landing.png" alt="SnapClass landing page with student and teacher portals" width="31%">
  <img src="Images/snap-teacher-flow-1-login.png" alt="Teacher login screen" width="31%">
  <img src="Images/snap-teacher-flow-2-dashboard.png" alt="Teacher attendance dashboard" width="31%">
</div>

### Teacher workflow

<div align="center">
  <img src="Images/snap-teacher-flow-3-create-course.png" alt="Create subject dialog" width="31%">
  <img src="Images/snap-teacher-flow-4-share-qr-or-link.png" alt="Share subject QR code and join link" width="31%">
  <img src="Images/snap-teacher-flow-5.2-photo-attendance.png" alt="Face attendance results review" width="31%">
</div>

<div align="center">
  <img src="Images/snap-teacher-flow-5.1-voice-attendance.png" alt="Voice attendance results review" width="31%">
  <img src="Images/snap-teacher-flow-5-see-stored-records.png" alt="Stored attendance records" width="31%">
</div>

### Student workflow

<div align="center">
  <img src="Images/snap-student-flow-2-enroll.png" alt="Student quick enrollment dialog" width="31%">
  <img src="Images/my.png" alt="Student quick enrollment dialog" width="31%">
  <img src="Images/snap-student-flow-3-dashboard.png" alt="Student enrolled subjects dashboard" width="31%">
</div>

## Features

### Teacher workflow

- Register and log in with a username and bcrypt-hashed password.
- Create subjects with a subject code, name, and section.
- Share a subject code and QR-based join link with students.
- Capture or upload multiple classroom photos for face-based attendance.
- Record classroom audio for bulk voice-based attendance.
- Review detected students before confirming attendance records.
- Browse attendance summaries grouped by session, subject, and subject code.

### Student workflow

- Register through the camera using a face profile.
- Optionally record a short voice sample during registration.
- Log in through face recognition.
- Enroll in a subject by entering its code or opening a generated join link.
- View enrolled subjects, total attendance entries, and attended counts.
- Unenroll from a subject.

### AI capabilities

- Detect faces in images with dlib's frontal face detector.
- Generate 128-dimensional face descriptors with the bundled `face_recognition_models` dlib models.
- Train an application-level linear SVM from stored student face embeddings.
- Generate 256-dimensional voice embeddings with Resemblyzer after 16 kHz audio loading and preprocessing.
- Segment bulk audio with `librosa.effects.split` and match segments to enrolled voice embeddings.

## How It Works

### Face attendance

```mermaid
flowchart TD
	A[Camera capture or uploaded classroom photos] --> B[dlib frontal face detector]
	B --> C[dlib shape predictor]
	C --> D[128D face descriptor]
	D --> E[Linear SVM trained from Supabase student embeddings]
	E --> F[Euclidean distance check at 0.6]
	F --> G[Student presence result]
	G --> H[Teacher reviews result]
	H --> I[Confirmed attendance_logs row in Supabase]
```

For each detected face, SnapClass computes a dlib descriptor. When at least two stored face identities are available, a linear `sklearn.svm.SVC` predicts the student ID; with one identity, the only stored identity is selected. The predicted descriptor is accepted when its Euclidean distance from the stored training descriptor is at most `0.6`. Detected students are then compared with the students enrolled in the selected subject.

### Voice attendance

```mermaid
flowchart TD
	A[Recorded classroom audio] --> B[librosa load at 16 kHz]
	B --> C[librosa non-silent segment detection]
	C --> D[Ignore segments shorter than 0.5 seconds]
	D --> E[Resemblyzer preprocessing and 256D embedding]
	E --> F[Dot-product similarity against enrolled voice profiles]
	F --> G[Accept match at threshold 0.65]
	G --> H[Teacher reviews result]
	H --> I[Confirmed attendance_logs row in Supabase]
```

Voice attendance only considers enrolled students that have a stored voice profile. Each sufficiently long audio segment is embedded and compared with candidate profiles; the strongest accepted score is retained per student.

## Architecture

```mermaid
flowchart TB
	U[Teacher or student] --> S[Streamlit app: app.py]
	S --> SC[Screen layer]
	SC --> C[Dialogs and reusable UI components]
	SC --> FP[Face pipeline]
	SC --> VP[Voice pipeline]
	SC --> DB[Database helper layer]
	FP --> DB
	VP --> DB
	DB --> SB[(Supabase)]
```

| Layer | Responsibility |
| --- | --- |
| `app.py` | Configures the Streamlit page, selects the current portal, and handles query-string subject enrollment. |
| Screens | Implements home, teacher login/dashboard, and student face-login/dashboard flows. |
| Components | Provides headers, footers, subject cards, dialogs, enrollment, subject sharing, and attendance review UI. |
| Face pipeline | Loads cached dlib models, creates face descriptors, trains the SVM, and predicts attendance candidates. |
| Voice pipeline | Loads a cached Resemblyzer encoder, creates voice embeddings, segments audio, and identifies speakers. |
| Database layer | Encapsulates Supabase queries and bcrypt password operations. |
| Streamlit configuration | Defines the light theme and reads Supabase credentials from Streamlit secrets. |

## Technology Stack

| Area | Technology | Use in SnapClass |
| --- | --- | --- |
| Language | Python | Application, UI orchestration, database helpers, and pipelines. |
| UI | Streamlit | Portals, forms, camera/audio inputs, dialogs, tables, and session state. |
| Database | Supabase Python client | Persistent teachers, students, subjects, enrollments, and attendance logs. |
| Authentication | `bcrypt` | Hashes teacher passwords and verifies login attempts. |
| Face detection and descriptors | `dlib`, `face_recognition_models` | Detects faces and computes 128-dimensional face descriptors. |
| Classification | scikit-learn `SVC` | Fits a linear, probability-enabled, class-balanced classifier over stored face embeddings. |
| Audio processing | `librosa`, `webrtcvad-wheels` | Loads audio at 16 kHz and detects non-silent segments. |
| Voice embeddings | Resemblyzer | Produces 256-dimensional utterance embeddings. |
| Image handling | Pillow, NumPy | Reads camera/uploaded images and converts them to arrays. |
| QR sharing | Segno | Generates PNG QR codes for subject join links. |
| Data display | pandas | Builds attendance result tables and teacher summaries. |

## Project Structure

```text
SnapClass/
├── app.py
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
├── src/
│   ├── components/
│   │   ├── dialog_add_photos.py
│   │   ├── dialog_attendance_results.py
│   │   ├── dialog_auto_enroll.py
│   │   ├── dialog_create_subject.py
│   │   ├── dialog_enroll.py
│   │   ├── dialog_share_subject.py
│   │   ├── dialog_voice_attendance.py
│   │   ├── footer.py
│   │   ├── header.py
│   │   └── subject_card.py
│   ├── database/
│   │   ├── config.py
│   │   └── db.py
│   ├── pipeline/
│   │   ├── face_pipeline.py
│   │   └── voice_pipeline.py
│   ├── screens/
│   │   ├── home_screen.py
│   │   ├── student_screen.py
│   │   └── teacher_screen.py
│   └── ui/
│       └── base_layout.py
└── README.md
```

## Data Model

The database helper code uses these Supabase tables and relationships:

```mermaid
erDiagram
	TEACHERS ||--o{ SUBJECTS : creates
	SUBJECTS ||--o{ SUBJECT_STUDENTS : contains
	STUDENTS ||--o{ SUBJECT_STUDENTS : enrolls
	STUDENTS ||--o{ ATTENDANCE_LOGS : receives
	SUBJECTS ||--o{ ATTENDANCE_LOGS : records
	TEACHERS {
		int teacher_id PK
		string username
		string password
		string name
	}
	STUDENTS {
		int student_id PK
		string name
		json face_embedding
		json voice_embedding
	}
	SUBJECTS {
		int subject_id PK
		string subject_code
		string name
		string section
		int teacher_id FK
	}
	SUBJECT_STUDENTS {
		int student_id FK
		int subject_id FK
	}
	ATTENDANCE_LOGS {
		int student_id FK
		int subject_id FK
		timestamp timestamp
		boolean is_present
	}
```

Embedding values are stored with student records. Attendance is written only after the teacher reviews and confirms the generated result table.

## Authentication and Security

- Teacher passwords are hashed with `bcrypt` before insertion and checked with `bcrypt.checkpw` during login.
- Supabase connection values are read from `st.secrets["SUPABASE_URL"]` and `st.secrets["SUPABASE_KEY"]` in `src/database/config.py`.
- `.streamlit/secrets.toml` is excluded by `.gitignore`; do not commit it or place credentials in this README.

The repository does not implement liveness detection, anti-spoofing, biometric encryption, formal role-based access control, or an audit-log system. Face and voice profiles are biometric data, so any deployment should apply appropriate consent, retention, access-control, and privacy practices.

## Installation

### Prerequisites

- Python 3.x
- A Supabase project with the tables and relationships expected by `src/database/db.py`
- Access to the Supabase URL and API key used by the application

### Setup

```bash
git clone https://github.com/Saurav-S-Mehta-07/SnapClass.git
cd SnapClass

python -m venv venv
```

Activate the environment:

**Windows PowerShell**

```powershell
venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` locally with your own project values:

```toml
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-api-key"
```

Keep this file private. The application expects the exact keys `SUPABASE_URL` and `SUPABASE_KEY`.

## Run Locally

```bash
streamlit run app.py
```

Then open the local URL printed by Streamlit, normally `http://localhost:8501`.

## Deployment

SnapClass is available at [snapclass-ai-07.streamlit.app](https://snapclass-ai-07.streamlit.app/). The repository does not include a deployment manifest; the application entry point for a Streamlit deployment is `app.py`.

For Streamlit Community Cloud, connect the GitHub repository, select `app.py` as the main file, and configure `SUPABASE_URL` and `SUPABASE_KEY` in the deployment's secrets settings. Never copy the local secrets file into source control.

## Use Cases

SnapClass is suitable as a classroom attendance prototype for schools, colleges, training centers, and other small instructional settings where a teacher can capture classroom images or record a short attendance session. It is presented as an engineering project, not as a validated biometric security product.

## Limitations

- Face matching depends on image quality, lighting, pose, and the quality of the single stored face profile.
- Voice matching depends on microphone quality, background noise, speaker overlap, and sufficiently long speech segments.
- The matching thresholds (`0.6` face distance and `0.65` voice similarity) are fixed in code and are not calibrated against a documented validation dataset.
- The repository does not include formal accuracy, precision, recall, F1, FAR/FRR, or ROC-AUC measurements.
- There is no liveness or anti-spoofing mechanism.
- Biometric data handling, retention, consent, and deletion policies must be designed before a real-world deployment.
- The application currently depends on a shared Supabase backend and Streamlit session state; scaling, observability, and granular authorization are not implemented here.

## Future Improvements

- Collect multiple face and voice samples per student and calibrate thresholds with held-out evaluation data.
- Add confidence reporting and metrics such as precision, recall, F1, FAR/FRR, and ROC-AUC.
- Improve noisy-room voice segmentation and speaker-overlap handling.
- Add liveness checks, stronger access control, audit logs, and explicit biometric data lifecycle controls.
- Add richer attendance analytics and a more scalable service boundary around the inference pipelines.

## Evaluation

No benchmark results are included in the repository. Claims about recognition accuracy should therefore not be inferred from this README; a future evaluation should use a documented dataset and report both recognition metrics and attendance-level error rates.

## Contributing

1. Fork the repository.
2. Create a focused branch for your change.
3. Run the application locally with the required Supabase secrets.
4. Open a pull request describing the behavior changed and how it was tested.

Please do not commit credentials, biometric samples, generated secrets, or the local `venv/` directory.

## License

No `LICENSE` file is currently present in the repository. Treat the project as having no declared open-source license until one is added by the copyright holder.

## Author

**Saurav S. Mehta**

BCA (AI & Data Science)

## Repository Notes

- The repository includes application screenshots and logos under `Images/`; it has no test suite, Dockerfile, CI workflow, or license file.
- The Streamlit UI also references externally hosted logo and mascot images; the local screenshots in `Images/` are the project documentation assets.