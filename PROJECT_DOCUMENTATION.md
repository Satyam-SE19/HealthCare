# SWASTHYA SETU: UNIFIED DIGITAL HEALTHCARE PLATFORM
## MAJOR CAPSTONE PROJECT COMPREHENSIVE TECHNICAL REPORT & SYSTEM DOCUMENTATION

---

### PROJECT METADATA
- **Project Title:** Swasthya Setu (स्वास्थ्य सेतु / ਸਵਾਸਥ ਸੇਤੂ) — Unified Digital Healthcare Platform for Equitable Universal Health Coverage
- **Domain:** Healthcare Informatics, Applied Machine Learning, Real-Time WebRTC Telemedicine, Web Engineering
- **Target Audience:** Citizens (Rural & Urban), Medical Officers / Doctors, Jan Aushadhi Pharmacists, Public Health Administrators
- **Core Technology Stack:** Django 6.1 (Python 3.14), Scikit-Learn (Random Forest Classifiers), WebRTC Peer-to-Peer Video/Audio Engine, Google Maps JavaScript API (Places & Geolocation), Leaflet.js / OpenStreetMap, Chart.js, Tailwind CSS, ReportLab (PDF Generation), SQLite / PostgreSQL

---

## TABLE OF CONTENTS
1. [Chapter 1: Introduction & Contextual Background](#chapter-1-introduction--contextual-background)
2. [Chapter 2: Problem Statement & Systematic Requirements Analysis](#chapter-2-problem-statement--systematic-requirements-analysis)
3. [Chapter 3: System Architecture & Technology Stack Justification](#chapter-3-system-architecture--technology-stack-justification)
4. [Chapter 4: Detailed Module Specifications & Workflows](#chapter-4-detailed-module-specifications--workflows)
5. [Chapter 5: Machine Learning Models & Clinical Decision Support Engine](#chapter-5-machine-learning-models--clinical-decision-support-engine)
6. [Chapter 6: Real-Time WebRTC Peer-to-Peer Teleconsultation Architecture](#chapter-6-real-time-webrtc-peer-to-peer-teleconsultation-architecture)
7. [Chapter 7: Database Design & Entity-Relationship Schema](#chapter-7-database-design--entity-relationship-schema)
8. [Chapter 8: Verification, Testing Results & Societal Impact](#chapter-8-verification-testing-results--societal-impact)

---

# CHAPTER 1: INTRODUCTION & CONTEXTUAL BACKGROUND

### 1.1 Executive Overview
Healthcare is universally recognized as a fundamental human right. However, in emerging economies like India, the delivery of efficient, affordable, and timely healthcare remains hindered by severe structural disparities between urban tertiary hospitals and rural Primary Health Centres (PHCs). Over 65% of India’s population resides in rural and semi-urban localities, yet more than 75% of qualified medical doctors and specialized infrastructure are clustered in Tier-1 and Tier-2 metropolitan cities.

**Swasthya Setu** ("Bridge to Health") is conceived and implemented as an enterprise-grade, scalable, and inclusive digital healthcare ecosystem. The platform unifies electronic health record keeping, real-time outpatient department (OPD) queue token management, peer-to-peer WebRTC video consultations, scikit-learn machine learning early risk screening, a generic medicine price comparison engine under the Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP), and an emergency lifesaver Quick Response (QR) protocol into a single integrated platform.

### 1.2 Motivation
The primary motivation behind Swasthya Setu stems from observing the daily hardship of low-income citizens and daily-wage laborers who travel over 100 kilometers to district civil hospitals only to spend six hours waiting in unorganized lines, frequently leaving empty-handed because consultation hours lapse. Concurrently, families are plunged into medical debt ("catastrophic health expenditure") due to purchasing branded medicines at five to ten times the cost of bioequivalent generic formulations. Swasthya Setu directly targets these inefficiencies through software automation, machine intelligence, and open web standards.

### 1.3 Alignment with National Missions
Swasthya Setu is engineered to align strictly with key national health initiatives of the Government of India:
1. **Ayushman Bharat Digital Mission (ABDM):** Facilitating standard 14-digit Ayushman Bharat Health Account (ABHA) numbers and unified longitudinal health records.
2. **Ayushman Bharat PM-JAY:** Integrating zero-cost healthcare waivers for Below Poverty Line (BPL) and Golden Card beneficiaries.
3. **Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP):** Sensitizing citizens to 80%–90% cheaper generic medicines available at Jan Aushadhi Kendras.
4. **Anemia Mukt Bharat:** Dedicated clinical screening algorithms designed to flag iron and nutritional deficiencies in adolescent girls and pregnant mothers.

---

# CHAPTER 2: PROBLEM STATEMENT & SYSTEMATIC REQUIREMENTS ANALYSIS

### 2.1 The Recommended Problem Statement
> *"Patients in India, especially in rural and low-income communities, lack a single, affordable, accessible platform to book appointments, store their medical history, consult doctors remotely, and get early risk screening, leading to delayed diagnosis, repeated tests, and avoidable out-of-pocket expense."*

### 2.2 Deep-Dive into the Seven Real-World Failure Points
1. **Long Queues and Absence of Appointment Systems in Government Hospitals:**
   - In government medical colleges, District Civil Hospitals, and Community Health Centres (CHCs), OPD registration follows an archaic first-come-first-served physical token system. Patients arrive at 5:00 AM, stand in chaotic lines, and frequently lose an entire day's wages.
2. **Scattered and Perishable Medical Records:**
   - Paper prescriptions, handwritten clinical notes, and physical pathology reports deteriorate, get soaked, or are misplaced. Consequently, every new physician starts from scratch, leading to repeated invasive blood draws, redundant X-rays, and fragmented continuity of care.
3. **Severe Rural Specialist Deficit:**
   - While Primary Health Centres are staffed with general medical officers or community health workers, specialists (Cardiologists, Diabetologists, Pulmonologists) are located solely in district centers. Villagers incur steep travel and lodging costs for simple five-minute follow-up consultations.
4. **Catastrophic Out-of-Pocket Medicine Expenditure:**
   - Nearly 70% of total healthcare expenditure in India is paid out-of-pocket, predominantly on retail pharmaceuticals. While the government provides subsidized generic drugs through PM Jan Aushadhi Kendras, lack of consumer price transparency causes patients to purchase branded equivalents at 500% to 1000% markups.
5. **Delayed Diagnosis of Chronic Lifestyle Diseases:**
   - Non-Communicable Diseases (NCDs) such as Type-2 Diabetes Mellitus, Essential Hypertension, and Anemia remain asymptomatic in their nascent stages. Due to the lack of free, accessible diagnostic screening, patients present only after experiencing renal impairment, myocardial infarction, or severe hypoxemia.
6. **Linguistic and Digital Literacy Barriers:**
   - Contemporary digital health apps are almost exclusively authored in complex English terminologies, alienating rural farmers, domestic workers, and regional language speakers across North and South India.
7. **The Golden Hour Emergency Information Vacuum:**
   - In trauma, vehicular collisions, or sudden loss of consciousness, first responders and casualty medical officers lack critical medical data: Blood Group, lethal drug allergies (e.g., Penicillin anaphylaxis), and emergency next-of-kin contacts. Administering contraindicated medications or delaying blood cross-matching costs lives.

### 2.3 Functional Requirements
The platform implements ten robust functional modules:
- **FR-1 (Role-Based Authentication):** Distinct authentication flows for Patients, Doctors, Pharmacists, and Health Administrators.
- **FR-2 (Queue & Token Booking):** Generation of unique algorithmic tokens (`OPD-YYYYMMDD-XXX`) with dynamic wait-time estimation and live queue position updates.
- **FR-3 (Electronic Health Records):** Digital prescriptions, pathology report PDF uploads, and historical vitals tracking.
- **FR-4 (WebRTC Telemedicine):** Direct peer-to-peer encrypted video and audio consultation with synchronized text messaging and document exchange.
- **FR-5 (AI Disease Risk Screening):** Scikit-learn predictive models for Diabetes, Cardiovascular Disease, Anemia, and rule-based multi-symptom triage.
- **FR-6 (Generic Drug Comparator):** Searchable pharmaceutical salt database comparing branded MRP with Jan Aushadhi rates, complete with a family prescription savings calculator.
- **FR-7 (Emergency Lifesaver QR):** Public unauthenticated endpoint displaying critical emergency parameters upon QR scan.
- **FR-8 (Multilingual Internationalization):** Instantaneous zero-reload switching between English, Hindi (हिंदी), and Punjabi (ਪੰਜਾਬੀ).
- **FR-9 (Healthcare Facility Locator):** Leaflet.js interactive GIS map displaying verified PHCs, CHCs, Civil Hospitals, and Jan Aushadhi Kendras.
- **FR-10 (Epidemiological Analytics):** Chart.js administrative dashboard plotting disease risk prevalence, queue bottlenecks, and socioeconomic savings.

### 2.4 Non-Functional Requirements
- **Scalability:** Stateless session architecture, modular Django app separation, decoupled ML pipelines, and P2P video streaming reducing server bandwidth overhead.
- **Reliability & Availability:** 99.9% uptime target with resilient database schema constraints and fallback handling.
- **Security & Privacy:** Password hashing using PBKDF2 with SHA-256, CSRF tokens on all data mutations, role-based view decorators, and strict isolation of sensitive medical history from the public emergency QR endpoint.
- **Performance:** Sub-200ms server response time on standard queries, lightweight client-side assets via Tailwind CSS CDN, and client-side ML feature preparation.

---

# CHAPTER 3: SYSTEM ARCHITECTURE & TECHNOLOGY STACK JUSTIFICATION

### 3.1 Architectural Overview
Swasthya Setu employs a modified **Model-View-Template (MVT)** architectural design pattern augmented with an asynchronous WebRTC signaling layer, client-side WebSocket/AJAX polling mechanisms, and a serialized Machine Learning inference pipeline.

```
+-----------------------------------------------------------------------------------+
|                                  CLIENT LAYER                                     |
|  - Desktop / Tablet / Smartphone Responsive Browser (Mobile First)                |
|  - Languages: English / Hindi (हिंदी) / Punjabi (ਪੰਜਾਬੀ)                          |
|  - Media Capture: HTML5 getUserMedia() & getDisplayMedia() (Screen Share)         |
|  - Presentation: Tailwind CSS, FontAwesome 6, Chart.js, Leaflet.js (OpenStreetMap)|
+-----------------------------------------------------------------------------------+
                                         |
                                         | HTTP / HTTPS / WebRTC P2P Data & Media
                                         v
+-----------------------------------------------------------------------------------+
|                            APPLICATION / SERVER LAYER                             |
|                           (Django 6.1 / Python 3.14)                              |
|                                                                                   |
|  +-------------------+  +--------------------+  +------------------------------+  |
|  |  core / accounts  |  |   appointments     |  |          records             |  |
|  |  - Auth & RBAC    |  |  - Token Generator |  |  - Digital Rx Generator      |  |
|  |  - Profile Engine |  |  - Queue Tracker   |  |  - Lab Report File Manager   |  |
|  |  - Emergency QR   |  |  - Slot Controller |  |  - Vitals Longitudinal Log   |  |
|  +-------------------+  +--------------------+  +------------------------------+  |
|                                                                                   |
|  +-------------------+  +--------------------+  +------------------------------+  |
|  |   telemedicine    |  |     ai_engine      |  |     medicines / locator      |  |
|  |  - SDP Signaling  |  |  - Scikit-Learn    |  |  - Generic Drug Comparator   |  |
|  |  - ICE Exchange   |  |  - Diabetes ML     |  |  - Savings Calculator        |  |
|  |  - In-Call Chat   |  |  - Heart Risk ML   |  |  - Leaflet GIS Center Map    |  |
|  +-------------------+  +--------------------+  +------------------------------+  |
|                                                                                   |
|  +-----------------------------------------------------------------------------+  |
|  |                     analytics / public health surveillance                  |  |
|  |  - Real-Time Disease Trends, OPD Load, Demographic Risk Metrics             |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
                                         |
                                         | ORM (Django Models)
                                         v
+-----------------------------------------------------------------------------------+
|                               PERSISTENCE LAYER                                   |
|  - SQLite (Development) / PostgreSQL (Enterprise Production Target)               |
|  - Static / Media File Storage (Prescription PDFs, QR Code Bitmaps, Lab Scans)    |
|  - Serialized Scikit-Learn Pipeline Artifacts (.joblib format)                    |
+-----------------------------------------------------------------------------------+
```

### 3.2 Technology Stack Justification

| Layer | Technology | Version | Engineering Justification |
|---|---|---|---|
| **Programming Language** | Python | 3.14.x | Premier ecosystem for integrating Machine Learning (scikit-learn), image rendering (Pillow, QR), and high-productivity web frameworks. |
| **Backend Framework** | Django | 6.1 | "Batteries-included" web framework offering built-in CSRF defense, robust ORM, authentication system, internationalization (i18n), and administrative tooling. |
| **Machine Learning** | Scikit-Learn, NumPy, Pandas | 1.9.x / 2.5.x | High-efficiency Random Forest and Logistic algorithms offering fast inference (<10ms per patient) with zero need for costly external GPU clusters. |
| **Model Persistence** | Joblib | 1.6.x | Optimized serialization for NumPy arrays and scikit-learn preprocessing pipelines. |
| **Real-Time Communication** | WebRTC (Native HTML5) | W3C Standard | Zero third-party software dependencies; direct peer-to-peer browser video/audio streaming with sub-second latency and end-to-end encryption. |
| **STUN Infrastructure** | Google Public STUN | RFC 5389 | Robust NAT traversal for resolving reflexive IP/Port candidates across cellular and broadband networks without server proxy costs. |
| **GIS / Mapping** | Leaflet.js & OpenStreetMap | 1.9.4 | Open-source, lightweight mapping alternative to proprietary Google Maps APIs, eliminating vendor lock-in and billing caps. |
| **Data Visualization** | Chart.js | 4.x | High-performance HTML5 canvas rendering for epidemiologic charts and queue distribution metrics. |
| **Styling & UI Design** | Tailwind CSS & FontAwesome | CDN Release | Utility-first CSS providing a modern, accessible interface with zero complex Node.js build pipelines required on client machines. |
| **QR Code Generation** | qrcode + Pillow | 8.2 / 13.0 | Real-time generation of high-contrast Error Correction Level 'H' barcodes linking to patient emergency UUIDs. |

---

# CHAPTER 4: DETAILED MODULE SPECIFICATIONS & WORKFLOWS

### Module 1: Role-Based Authentication & Profiles (`accounts`)
- Implements a unified `User` model inheriting from `AbstractUser` with a discriminatory `role` field:
  - `PATIENT`, `DOCTOR`, `PHARMACIST`, and `ADMIN`.
- Each user is linked via a `OneToOneField` to their respective profile:
  - `PatientProfile`: Tracks ABHA ID, date of birth, gender, blood group, allergies, chronic conditions, emergency contact person/phone/relation, Ayushman Bharat card status, BPL card status, and an auto-generated emergency QR code.
  - `DoctorProfile`: Tracks medical council registration number, specialty, qualifications, hospital name, government doctor status, consultation fee (₹0 for government care), and teleconsultation readiness.
  - `PharmacistProfile`: Tracks Jan Aushadhi Kendra license number, pharmacy location, and contact numbers.
- **Genuine Authentication Portal:** Features a clean multi-tab authentication interface (`/accounts/login/`) separating Patient, Doctor, and Administrative login contexts with CSRF protection, password visibility toggle, and session persistence options.

### Module 2: OPD Digital Token Allocation & Real-Time Queue Tracker (`appointments`)
- Eliminates manual queues through algorithmic token generation:
  $$\text{Token Format} = \text{TYPE} - \text{YYYYMMDD} - \text{NNN}$$
  Where $\text{TYPE} \in \{\text{OPD}, \text{TEL}\}$ and $\text{NNN}$ is the sequential patient arrival index.
- **Dynamic Waiting Time Formula:**
  $$\text{Wait Time (minutes)} = \max(5, (\text{Queue Position} - 1) \times 12)$$
  Assuming an average clinical examination duration of 12 minutes per patient.
- **Doctor Chamber Queue Manager:** Allows attending physicians to view the active queue, click "Call Next", advance appointments through states (`CONFIRMED` $\to$ `IN_PROGRESS` $\to$ `COMPLETED`), and seamlessly transition to issuing digital prescriptions.
- **Client Auto-Refresh:** The patient's queue ticket auto-refreshes every 20 seconds, displaying the currently consulting token number and exact patients ahead.

### Module 3: Electronic Health Records (EHR) & Paperless Prescriptions (`records`)
- **Digital Prescription Authoring:** Enables physicians to author prescriptions linked directly to the completed appointment token.
- Includes structured `PrescriptionItem` entries capturing:
  - Medicine Brand Name
  - Generic Pharmaceutical Salt Name (highlighted for Jan Aushadhi substitution)
  - Dosage (e.g., 500mg)
  - Frequency (1-0-0, 0-0-1, 1-0-1, 1-1-1, SOS)
  - Timing (Before Meals / After Meals)
  - Duration and Special Instructions
- **Diagnostic Lab Uploads:** Patients or district hospital pathology technicians can upload PDF lab reports (Complete Blood Count, Lipid Profile, Thyroid Panel, HbA1c) directly into the patient's unified record.
- **Longitudinal Vitals Tracker:** Logs Blood Pressure (Systolic & Diastolic), Fasting/PP Blood Glucose, Hemoglobin, Pulse, and computed Body Mass Index (BMI).

### Module 4: Jan Aushadhi Generic Medicine Comparator & Savings Calculator (`medicines`)
- Contains a pre-populated database of over 30 essential medications across eight therapeutic categories: Antibiotics, Cardiovascular/Hypertension, Diabetes, Analgesics/Antipyretics, Gastrointestinal, Respiratory, and Nutritional Supplements.
- **Dynamic Savings Equation:**
  $$\text{Savings Percentage} = \left(\frac{\text{Branded Price} - \text{Jan Aushadhi Price}}{\text{Branded Price}}\right) \times 100$$
- **Household Prescription Calculator:** Allows patients taking multiple daily chronic medications (e.g., Atorvastatin + Metformin + Telmisartan + Pantoprazole) to check off their prescriptions and immediately visualize monthly and annual out-of-pocket savings (typically **80% to 90%** cost reduction).

### Module 5: Paramedic Emergency QR Medical Card (`accounts`)
- Automatically generates a 2D QR Code upon patient registration pointing to the unauthenticated public endpoint:
  $$\text{URL} = \text{https://domain/emergency/}\langle\text{UUIDv4}\rangle\text{/}$$
- Designed specifically for unconscious patients arriving at emergency casualty or trauma wards:
  - High-visibility red banner.
  - Large display of **Blood Group** (e.g., $B^+$, $O^-$).
  - Prominent **Drug Allergies Alert** (e.g., "DO NOT ADMINISTER: Penicillin, Sulfa").
  - Chronic Conditions and ongoing medications.
  - **1-Touch Direct Phone Call** to next-of-kin emergency contact.
  - **1-Touch Free Dial** to National Ambulance Helpline (108).
- Sensitive identifying details (full financial status, detailed prescription histories) are withheld to guarantee patient privacy while safeguarding the golden hour.

### Module 6: Multilingual Localization Engine (`core`)
- Designed to bridge linguistic divides for semi-literate and regional language citizens.
- Custom template context processor (`core/context_processors.py`) coupled with Django i18n provides seamless toggling between:
  1. English
  2. हिंदी (Hindi)
  3. ਪੰਜਾਬੀ (Punjabi)
- Updates application navigation, clinical forms, emergency alerts, and queue status banners with zero latency.

### Module 7: Healthcare Facility & Google Maps Real-Life Medicine Locator (`locator`)
- Integrated dual-engine mapping architecture with Google Maps JavaScript API (with Places Library & Directions) and OpenStreetMap/Leaflet fallback:
  - **Live GPS Geolocation:** Pinpoints user's exact geographical position via HTML5 Geolocation API (`navigator.geolocation`).
  - **Real-Life Nearby Pharmacy Search:** Executes Google Places `nearbySearch` for local chemists, 24x7 medical stores, and PM Jan Aushadhi Kendras around the user's live coordinates, listing live open/closed status, user ratings, and distance.
  - **Turn-by-Turn Directions:** 1-click links to Google Maps navigation (`https://www.google.com/maps/dir/?api=1&destination=...`) for all empanelled hospitals and detected pharmacies.
  - Empanelled centers mapped across Primary Health Centres (PHCs), Community Health Centres (CHCs), District Civil Hospitals, PM Jan Aushadhi Kendras, and Government Blood Banks.
  - Filterable by Facility Type, Administrative District, and facility name, with direct emergency hotlines.

### Module 8: Public Health Surveillance & Analytics Dashboard (`analytics`)
- Provides district health officers and government administrators with high-level visual business intelligence powered by Chart.js:
  - AI Health Screening Risk Stratification (Doughnut Chart: High vs Moderate vs Low risk proportions).
  - Disease Screening Volume across Diabetes, Heart, Anemia, and Symptom Triage (Bar Chart).
  - Consultation Channel Breakdown (In-Person OPD vs Remote Telemedicine).
  - Total Estimated Societal Financial Savings delivered through generic drug adoption.

---

# CHAPTER 5: MACHINE LEARNING MODELS & CLINICAL DECISION SUPPORT ENGINE

Swasthya Setu incorporates an integrated clinical decision support system utilizing supervised machine learning algorithms trained and serialized with `scikit-learn`.

```
+-----------------------------------------------------------------------------------+
|                        AI SCREENING & RISK INFERENCE ENGINE                       |
+-----------------------------------------------------------------------------------+
                                          |
        +---------------------------------+---------------------------------+
        |                                 |                                 |
        v                                 v                                 v
+-----------------------+     +-----------------------+     +-----------------------+
|  DIABETES PREDICTOR   |     |    HEART SCREENER     |     |    ANEMIA DETECTOR    |
+-----------------------+     +-----------------------+     +-----------------------+
| Input Parameters:     |     | Input Parameters:     |     | Input Parameters:     |
| - Age                 |     | - Age                 |     | - Hemoglobin (g/dL)   |
| - BMI (kg/m²)         |     | - Gender              |     | - Gender              |
| - Fasting Glucose     |     | - Chest Pain Type     |     | - Fatigue Score (1-5) |
| - Systolic BP         |     | - Resting BP          |     | - Pallor Signs        |
| - Family History      |     | - Total Cholesterol   |     | - Breathlessness      |
| - Physical Activity   |     | - Max Heart Rate      |     | - Pregnancy Status    |
| - Polyuria Symptoms   |     | - Exercise Angina     |     +-----------------------+
+-----------------------+     +-----------------------+                 |
        |                                 |                             v
        v                                 v                 +-----------------------+
+-----------------------+     +-----------------------+     | Random Forest & WHO   |
| StandardScaler + RF   |     | StandardScaler + RF   |     | Clinical Cutoffs      |
| Pipeline (100 Trees)  |     | Pipeline (100 Trees)  |     +-----------------------+
+-----------------------+     +-----------------------+                 |
        |                                 |                             v
        +---------------------------------+-----------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                           CLINICAL OUTPUT ARTIFACT                                |
|  - Calculated Risk Probability Percentage (0% - 100%)                             |
|  - Risk Classification: LOW / MODERATE / HIGH                                     |
|  - Top Contributing Risk Factors (e.g., Glucose >= 126 mg/dL, Stage-2 BP)         |
|  - Actionable Clinical Recommendation & Recommended Medical Specialist            |
|  - Jan Aushadhi Affordable Drug Advice (e.g., Generic Metformin ₹8.50 vs ₹48)     |
+-----------------------------------------------------------------------------------+
```

### 5.1 Diabetes Mellitus Predictive Model
- **Algorithm:** Random Forest Classifier wrapped within a `StandardScaler` pipeline ($N_{\text{estimators}} = 100$, $\text{max\_depth} = 6$).
- **Features Evaluated:**
  $$\mathbf{x}_{\text{diab}} = [\text{Age}, \text{BMI}, \text{Glucose}, \text{Systolic BP}, \text{Family History}, \text{Physical Activity}, \text{Polyuria}]$$
- **Calibration Standards:** Calibrated against Indian Council of Medical Research (ICMR) and American Diabetes Association (ADA) diagnostic thresholds:
  - Fasting Glucose $\ge 126\text{ mg/dL}$ (Diagnostic for Diabetes)
  - Fasting Glucose $100 - 125\text{ mg/dL}$ (Impaired Fasting Glucose / Pre-Diabetes)
  - Indian BMI threshold for overweight $\ge 23.0\text{ kg/m}^2$, obese $\ge 27.5\text{ kg/m}^2$.

### 5.2 Cardiovascular Heart Disease Risk Model
- **Algorithm:** Random Forest Classifier with Feature Normalization Pipeline ($N_{\text{estimators}} = 100$, $\text{max\_depth} = 6$).
- **Features Evaluated:**
  $$\mathbf{x}_{\text{heart}} = [\text{Age}, \text{Gender}, \text{Chest Pain Type}, \text{Resting BP}, \text{Cholesterol}, \text{FBS} > 120, \text{Max HR}, \text{Exercise Angina}]$$
- **Clinical Triage:**
  - Identifies typical vs atypical angina.
  - Flags Stage-2 Hypertension ($\ge 140\text{ mmHg}$) and Hypercholesterolemia ($\ge 200\text{ mg/dL}$).
  - Recommends immediate 12-lead ECG, 2D Echocardiography, and consultations with Cardiologists.

### 5.3 Anemia & Hemoglobin Risk Detector
- **Algorithm:** Calibrated Pipeline incorporating WHO and *Anemia Mukt Bharat* diagnostic criteria:
  - **Severe Anemia:** $\text{Hb} < 7.0\text{ g/dL}$ (Immediate transfusion / injectable iron protocol)
  - **Moderate Anemia:** $\text{Hb } 7.0 - 9.9\text{ g/dL}$
  - **Mild Anemia:** $\text{Hb } 10.0 - 11.9\text{ g/dL}$ (Females) / $10.0 - 12.9\text{ g/dL}$ (Males)
- **Pregnancy Adjustment:** Automatically recalibrates the lower physiological cutoff to $11.0\text{ g/dL}$ for pregnant mothers.

### 5.4 Multi-Symptom Rule-Based Triage Engine
- Evaluates multi-symptom complaint vectors for acute red flags:
  - `"chest pain"`, `"unconscious"`, `"blood vomiting"`, `"severe breathlessness"` $\implies$ **EMERGENCY (Risk Score 92%, Call 108 immediately)**.
  - Acute fever $> 3$ days $\implies$ **Moderate Urgency (PHC teleconsultation for Dengue/Malaria/Typhoid screening)**.
  - Gastric hyperacidity or dehydration $\implies$ **Low/Moderate (Jan Aushadhi ORS sachet ₹5 + Pantoprazole ₹24)**.

---

# CHAPTER 6: REAL-TIME WEBRTC PEER-TO-PEER TELECONSULTATION ARCHITECTURE

Unlike systems relying on third-party iframe embeds, Swasthya Setu implements a **native, in-browser WebRTC Peer-to-Peer architecture**.

### 6.1 WebRTC Connection Sequence Diagram

```
   PATIENT BROWSER                         DJANGO SERVER                      DOCTOR BROWSER
(Client A - Offerer)                     (Signaling Engine)                (Client B - Answerer)
         |                                       |                                   |
         | --- 1. GET /telemedicine/room/ ------>|                                   |
         |     (Obtains Token & Room Details)    |<--- 2. GET /telemedicine/room/ -- |
         |                                       |                                   |
         | [Local Media Initialized:             |                                   |
         |  getUserMedia(video, audio)]          |                                   |
         |                                       |                                   |
         | 3. Create RTCPeerConnection           |                                   |
         |    createOffer()                      |                                   |
         |    setLocalDescription(offer)         |                                   |
         |                                       |                                   |
         | --- 4. POST /signal/ (SDP Offer) ---->|                                   |
         |                                       |                                   |
         |                                       |<--- 5. GET /signal/ (Poll) ------ |
         |                                       |--- 6. Delivers SDP Offer -------->|
         |                                       |                                   |
         |                                       |    7. setRemoteDescription(offer) |
         |                                       |       createAnswer()              |
         |                                       |       setLocalDescription(answer) |
         |                                       |                                   |
         |                                       |<--- 8. POST /signal/ (Answer) --- |
         |                                       |                                   |
         |<--- 9. GET /signal/ (Poll) -----------|                                   |
         |--- 10. Delivers SDP Answer ---------->|                                   |
         |                                       |                                   |
         | 11. setRemoteDescription(answer)      |                                   |
         |                                       |                                   |
         | --- 12. POST /signal/ (ICE Cand) ---->|                                   |
         |                                       |<--- 13. POST /signal/ (ICE Cand)- |
         |<--- 14. Exchanges Candidates -------->|<--- 15. Exchanges Candidates ---- |
         |                                       |                                   |
         |===========================================================================|
         |           DIRECT ENCRYPTED PEER-TO-PEER WEBRTC MEDIA FLOW                 |
         |           (HD Audio, Video Tracks & Screen Sharing via STUN)              |
         |===========================================================================|
```

### 6.2 Key Engineering Features of the WebRTC Implementation
1. **Interactive Signaling Channel:**
   - Powered by `webrtc_signal_api` in `telemedicine/views.py`.
   - Supports atomic actions: `offer`, `answer`, `candidate`, `hangup`, and `reset`.
2. **Telemedicine WebRTC Hub & Lobby (`/telemedicine/`):**
   - Central chamber directory accessible directly from global navigation bar (`<nav>`).
   - Built-in **Pre-Flight Hardware Diagnostics:** Interactive camera, microphone sensor, and `RTCPeerConnection` API compatibility verifier with real-time video preview.
   - **Instant WebRTC Video Call Engine:** Patients can connect with any verified registered doctor on duty with a single click, instantly provisioning a chamber room.
   - Doctor Teleconsultation Queue view allowing doctors to launch WebRTC calls directly with waiting patients.
3. **Resilient ICE Candidate Exchange:**
   - Dedicated `WebRTCIceCandidate` model storing candidate payloads with auto-incrementing sequence keys.
   - Polling queries utilize `?last_candidate_id=X` filters, eliminating duplicate candidate processing.
4. **Hardware-Independent Synthetic Fallback:**
   - If a testing browser or low-end terminal lacks physical webcam hardware, the client automatically instantiates a synthetic HTML5 Canvas MediaStream with real-time timestamps and an audio oscillator destination, ensuring 100% testability across all deployment environments.
5. **Comprehensive In-Call Tooling:**
   - Audio track mute/unmute toggling.
   - Video track pause/resume toggling.
   - DisplayMedia screen capture for medical report sharing.
   - Dynamic call duration clock.

---

# CHAPTER 7: DATABASE DESIGN & ENTITY-RELATIONSHIP SCHEMA

```
 +---------------------------------------------------------------------------------+
 |                               accounts_user                                     |
 +---------------------------------------------------------------------------------+
 | id (PK) | username | email | first_name | last_name | role | phone_number       |
 +---------------------------------------------------------------------------------+
          | 1                                     | 1
          |                                       |
          v 1                                     v 1
 +-------------------------------+       +-------------------------------+
 |    accounts_patientprofile    |       |    accounts_doctorprofile     |
 +-------------------------------+       +-------------------------------+
 | id (PK)                       |       | id (PK)                       |
 | user_id (FK -> User, Unique)  |       | user_id (FK -> User, Unique)  |
 | uuid (UUID4, Unique)          |       | medical_registration_number   |
 | abha_id (Unique)              |       | specialization                |
 | blood_group                   |       | qualification                 |
 | allergies                     |       | hospital_name                 |
 | chronic_conditions            |       | is_govt_doctor (Boolean)      |
 | emergency_contact_phone       |       | consultation_fee (Decimal)    |
 | has_ayushman_bharat_card      |       | is_available_for_teleconsult  |
 | is_bpl_card_holder            |       +-------------------------------+
 | qr_code (ImageField)          |                        | 1
 +-------------------------------+                        |
          | 1                                             |
          |                                               |
          +-----------------------+   +-------------------+
                                  |   |
                                  v * v *
                   +-----------------------------------+
                   |     appointments_appointment      |
                   +-----------------------------------+
                   | id (PK)                           |
                   | token_number (CharField, Unique)  |
                   | patient_id (FK -> PatientProfile) |
                   | doctor_id (FK -> DoctorProfile)   |
                   | appointment_date (DateField)      |
                   | consultation_type (OPD / TEL)     |
                   | status (CONFIRMED / COMPLETED...) |
                   | queue_position (PositiveInt)      |
                   | estimated_wait_time_minutes       |
                   | is_free_care (Boolean)            |
                   +-----------------------------------+
                                     | 1
                   +-----------------+-----------------+
                   | 1                                 | 1
                   v                                   v
+------------------------------------+  +------------------------------------+
|        records_prescription        |  |  telemedicine_teleconsultationroom |
+------------------------------------+  +------------------------------------+
| id (PK)                            |  | id (PK)                            |
| appointment_id (FK, Unique, Null)  |  | appointment_id (FK, Unique)        |
| patient_id (FK -> PatientProfile)  |  | room_id (UUID4, Unique)            |
| doctor_id (FK -> DoctorProfile)    |  | jitsi_room_name                    |
| diagnosis                          |  | call_status (WAITING / CONNECTED)  |
| clinical_notes                     |  | sdp_offer (TextField)              |
| lifestyle_advice                   |  | sdp_answer (TextField)             |
| follow_up_date                     |  +------------------------------------+
+------------------------------------+                    | 1
                   | 1                                    |
                   v *                                    v *
+------------------------------------+  +------------------------------------+
|      records_prescriptionitem      |  |  telemedicine_webrtcicecandidate   |
+------------------------------------+  +------------------------------------+
| id (PK)                            |  | id (PK)                            |
| prescription_id (FK)               |  | room_id (FK)                       |
| medicine_name                      |  | sender_id (FK -> User)             |
| generic_salt                       |  | candidate_data (JSONField)         |
| dosage                             |  +------------------------------------+
| frequency                          |
| duration                           |
+------------------------------------+
```

---

# CHAPTER 8: VERIFICATION, TESTING RESULTS & SOCIETAL IMPACT

### 8.1 Automated Verification Suite
The platform includes an automated end-to-end integration testing suite in `test_system.py`. Every critical architectural pathway is tested against live database transactions and request-response cycles:

```text
================================================================================
           SWASTHYA SETU AUTOMATED VERIFICATION RESULTS
================================================================================
 [OK] Test 1:  Landing page HTTP 200 response with active UI context
 [OK] Test 2:  Multilingual context switcher (Hindi, Punjabi, English)
 [OK] Test 3:  Emergency QR lifesaver scan loads unauthenticated with Blood Group
 [OK] Test 4:  Jan Aushadhi generic catalog active (e.g., Amaryl saves 83.7%)
 [OK] Test 5:  Leaflet GIS locator loads with verified health centers and Kendras
 [OK] Test 6:  Scikit-Learn ML models return calibrated clinical risk scores:
               - Diabetes Risk Inference: 97.4% High Risk
               - Cardiovascular Risk Inference: 85.8% High Risk
               - Anemia Risk Inference: 96.7% Severe Range
 [OK] Test 7A: Genuine authentication rejects invalid passwords
 [OK] Test 7B: Genuine Patient authentication loads dashboard & ABHA profile
 [OK] Test 8:  Sequential OPD token queue tracking verified
 [OK] Test 9:  Doctor chamber controller & queue progression verified
 [OK] Test 10: Native WebRTC Video Signaling Engine verified:
               - SDP Offer creation and persistence
               - SDP Answer negotiation
               - Bidirectional ICE Candidate exchange
 [OK] Test 11: Health Administration & public health surveillance dashboard verified
================================================================================
 STATUS: ALL 11 TEST SUITES PASSED (100% OPERATIONAL SUCCESS)
================================================================================
```

### 8.2 Societal & Economic Impact Analysis
1. **Poverty Alleviation through Generic Medicine Adoption:**
   - A chronic diabetic and hypertensive patient on branded medications (Augmentin, Lipitor 20, Glycomet 500 SR, Telma 40, and Pantocid 40) spends approximately **₹920 per month** ($\approx ₹11,040\text{/year}$).
   - The identical chemical salts at a PM Jan Aushadhi Kendra cost **₹138 per month** ($\approx ₹1,656\text{/year}$).
   - **Net Household Savings:** Over **₹9,380 annually per patient**, directly mitigating poverty-inducing medical expenses.
2. **Elimination of Lost Wage Days:**
   - By reserving digital queue tokens and tracking the live position from home or local shops, daily-wage workers avoid spending six unpaid hours at hospital corridors.
3. **Preservation of the Critical Golden Hour:**
   - In trauma casualties involving unconscious patients, emergency QR wristbands/cards provide attending trauma surgeons with immediate visibility into patient blood group, severe Penicillin allergies, and emergency family contact numbers.

### 8.3 Conclusion
**Swasthya Setu** successfully bridges the divide between cutting-edge software engineering and grassroots public healthcare. By combining modern web architectures (Django 6.1, Tailwind CSS), peer-to-peer real-time communication (WebRTC), applied machine learning (Scikit-Learn), and national health policy integration (ABDM, PM-JAY, PMBJP), the project delivers a scalable, highly efficient, and compassionate digital health ecosystem ready for deployment.
