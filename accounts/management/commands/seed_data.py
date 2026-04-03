"""
Management command to seed sample HMS data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
import datetime, uuid


class Command(BaseCommand):
    help = "Seed sample doctors, patients, appointments, and bills"

    def handle(self, *args, **options):
        from accounts.models import CustomUser
        from doctors.models import Doctor
        from patients.models import Patient
        from appointments.models import Appointment
        from billing.models import Bill

        # ── Doctors ────────────────────────────────────────────
        doctors_data = [
            ("drsmith",  "John",   "Smith",   "CARDIOLOGY",   "9876543210", 800.00,  12),
            ("drgupta",  "Priya",  "Gupta",   "NEUROLOGY",    "9876543211", 1000.00, 8),
            ("drkhan",   "Arif",   "Khan",    "ORTHOPEDICS",  "9876543212", 700.00,  15),
            ("drlee",    "Angela", "Lee",     "PEDIATRICS",   "9876543213", 600.00,  6),
            ("drmehta",  "Sanjay", "Mehta",   "GENERAL",      "9876543214", 500.00,  10),
        ]
        created_doctors = []
        for uname, fn, ln, spec, ph, fee, exp in doctors_data:
            if CustomUser.objects.filter(username=uname).exists():
                self.stdout.write(f"  Skip doctor {uname} (exists)")
                created_doctors.append(Doctor.objects.get(user__username=uname))
                continue
            u = CustomUser.objects.create_user(uname, f"{uname}@hms.com", "doc12345")
            u.user_type = "DOCTOR"
            u.save()
            d = Doctor.objects.create(
                user=u, doctor_id=f"DOC-{u.id:04d}",
                first_name=fn, last_name=ln, speciality=spec,
                phone=ph, consultation_fee=fee, experience_years=exp,
                available_days=["Mon", "Tue", "Wed", "Thu", "Fri"],
                available_time_slots=["09:00-12:00", "14:00-17:00"],
                bio=f"Experienced {spec.title()} specialist with {exp} years of clinical practice.",
                email=f"{uname}@hms.com",
            )
            created_doctors.append(d)
            self.stdout.write(self.style.SUCCESS(f"  Created doctor: {d}"))

        # ── Patients ───────────────────────────────────────────
        patients_data = [
            ("john_doe",    "John",    "Doe",     "john@example.com",  "9001234567", "1990-05-15", "M", "O+", "123 Main St, City",  "9009876543"),
            ("jane_smith",  "Jane",    "Smith",   "jane@example.com",  "9001234568", "1985-08-20", "F", "A+", "456 Oak Ave, Town",   "9009876544"),
            ("ravi_kumar",  "Ravi",    "Kumar",   "ravi@example.com",  "9001234569", "1992-03-10", "M", "B+", "789 Pine Rd, Village","9009876545"),
            ("sara_jones",  "Sara",    "Jones",   "sara@example.com",  "9001234570", "1998-11-25", "F", "AB+","321 Elm St, Metro",   "9009876546"),
            ("ali_hassan",  "Ali",     "Hassan",  "ali@example.com",   "9001234571", "1978-07-04", "M", "B-", "654 Cedar Ln, Park",  "9009876547"),
        ]
        created_patients = []
        for uname, fn, ln, em, ph, dob, gen, bg, addr, ec in patients_data:
            if CustomUser.objects.filter(username=uname).exists():
                self.stdout.write(f"  Skip patient {uname} (exists)")
                created_patients.append(Patient.objects.get(user__username=uname))
                continue
            u = CustomUser.objects.create_user(uname, em, "pat12345")
            u.user_type = "PATIENT"
            u.save()
            p = Patient.objects.create(
                user=u, patient_id=f"PAT-{u.id:04d}",
                first_name=fn, last_name=ln, email=em, phone=ph,
                date_of_birth=dob, gender=gen, blood_group=bg,
                address=addr, emergency_contact=ec,
            )
            created_patients.append(p)
            self.stdout.write(self.style.SUCCESS(f"  Created patient: {p}"))

        # ── Appointments ───────────────────────────────────────
        statuses = ["CONFIRMED", "PENDING", "COMPLETED", "CONFIRMED", "CANCELLED"]
        times = [datetime.time(9, 0), datetime.time(10, 30), datetime.time(14, 0),
                 datetime.time(11, 0), datetime.time(15, 30)]
        for i, patient in enumerate(created_patients):
            if Appointment.objects.filter(patient=patient).exists():
                self.stdout.write(f"  Skip appointment for {patient} (exists)")
                continue
            doc = created_doctors[i % len(created_doctors)]
            appt_date = datetime.date.today() + datetime.timedelta(days=i - 1)
            try:
                a = Appointment.objects.create(
                    patient=patient, doctor=doc,
                    appointment_date=appt_date, appointment_time=times[i],
                    reason="General checkup and routine consultation",
                    status=statuses[i],
                )
                self.stdout.write(self.style.SUCCESS(f"  Created appointment: {a}"))
            except Exception as e:
                self.stdout.write(self.style.WARNING(f"  Appointment skip: {e}"))

        # ── Bills ──────────────────────────────────────────────
        bill_types = ["CONSULTATION", "MEDICINE", "TESTS"]
        amounts = [800, 350, 1200]
        for i, patient in enumerate(created_patients[:3]):
            if Bill.objects.filter(patient=patient).exists():
                self.stdout.write(f"  Skip bill for {patient} (exists)")
                continue
            Bill.objects.create(
                patient=patient,
                bill_number=f"BILL-{uuid.uuid4().hex[:8].upper()}",
                bill_type=bill_types[i % 3],
                description="Medical services rendered",
                amount=amounts[i % 3],
                tax_amount=amounts[i % 3] * 0.05,
                status="PENDING" if i % 2 == 0 else "PAID",
                payment_date=datetime.date.today() if i % 2 != 0 else None,
            )
            self.stdout.write(self.style.SUCCESS(f"  Created bill for: {patient}"))

        self.stdout.write(self.style.SUCCESS("\n✅  Sample data seeded successfully!"))
