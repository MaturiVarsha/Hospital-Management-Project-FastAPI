from fastapi import FastAPI, Query, Body

app = FastAPI(
    title="Hospital Management System API",
    description="FastAPI backend for Hospital Management System"
)


# Sample patient data
patients = [
    {
        "id": 1,
        "patient_name": "Ravi Kumar",
        "age": 34,
        "gender": "Male",
        "blood_group": "O+",
        "disease": "Fever",
        "doctor": "Dr. Sharma",
        "room_type": "General",
        "admission_status": "Admitted"
    },
    {
        "id": 2,
        "patient_name": "Priya Singh",
        "age": 28,
        "gender": "Female",
        "blood_group": "A+",
        "disease": "Diabetes",
        "doctor": "Dr. Mehta",
        "room_type": "Private",
        "admission_status": "Under Observation"
    },
    {
        "id": 3,
        "patient_name": "Arjun Reddy",
        "age": 45,
        "gender": "Male",
        "blood_group": "B+",
        "disease": "BP",
        "doctor": "Dr. Rao",
        "room_type": "Semi-Private",
        "admission_status": "Admitted"
    },
    {
        "id": 4,
        "patient_name": "Lakshmi Devi",
        "age": 60,
        "gender": "Female",
        "blood_group": "AB+",
        "disease": "Arthritis",
        "doctor": "Dr. Sharma",
        "room_type": "ICU",
        "admission_status": "Admitted"
    },
    {
        "id": 5,
        "patient_name": "Mohammed Aslam",
        "age": 38,
        "gender": "Male",
        "blood_group": "O-",
        "disease": "Typhoid",
        "doctor": "Dr. Khan",
        "room_type": "General",
        "admission_status": "Discharged"
    }
]


# Home route
@app.get("/")
def home():
    return {"message": "Hospital Management API is running!"}


# Get all patients
@app.get("/patients")
def get_patients():
    if not patients:
        return {"message": "No patients found"}

    return patients


# Get patient by ID
@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):

    for patient in patients:
        if patient["id"] == patient_id:
            return patient

    return {"message": f"Patient with ID {patient_id} not found"}


# Filter patients
@app.get("/patients/filter")
def filter_patients(
    gender: str = Query(None),
    blood_group: str = Query(None),
    disease: str = Query(None),
    admission_status: str = Query(None)
):

    result = patients

    if gender:
        result = [
            patient for patient in result
            if patient["gender"].lower() == gender.lower()
        ]

    if blood_group:
        result = [
            patient for patient in result
            if patient["blood_group"].lower() == blood_group.lower()
        ]

    if disease:
        result = [
            patient for patient in result
            if patient["disease"].lower() == disease.lower()
        ]

    if admission_status:
        result = [
            patient for patient in result
            if patient["admission_status"].lower() == admission_status.lower()
        ]

    if not result:
        return {"message": "No matching patients found"}

    return result


# Register new patient
@app.post("/patients")
def add_patient(patient: dict = Body(...)):

    for existing_patient in patients:
        if existing_patient["id"] == patient["id"]:
            return {"message": "Patient ID already exists"}

    patients.append(patient)

    return {
        "message": "Patient registered successfully",
        "patient": patient
    }


# Update patient
@app.put("/patients/{patient_id}")
def update_patient(
    patient_id: int,
    patient_data: dict = Body(...)
):

    for patient in patients:

        if patient["id"] == patient_id:

            patient.update(patient_data)

            return {
                "message": "Patient updated successfully",
                "patient": patient
            }

    return {
        "message": f"Patient with ID {patient_id} not found"
    }


# Delete patient
@app.delete("/patients/{patient_id}")
def delete_patient(patient_id: int):

    for index, patient in enumerate(patients):

        if patient["id"] == patient_id:

            deleted_patient = patients.pop(index)

            return {
                "message": "Patient deleted successfully",
                "patient": deleted_patient
            }

    return {
        "message": f"Patient with ID {patient_id} not found"
    }