import json
import os
import asyncio
from lib.db import db
from lib.auth import hash_password

INITIAL_SUBJECTS = json.loads("[{\"id\": \"3010416f-ac4a-5047-9202-6c991472aa23\", \"code\": \"CS-801\", \"name\": \"Machine Learning\", \"credits\": 4, \"faculty\": \"Prof. Rajneesh Kumar\", \"attendance_pct\": 91.2, \"progress_pct\": 78}, {\"id\": \"6b89589e-3749-504a-a85d-a7b4c131d445\", \"code\": \"CS-802\", \"name\": \"Cloud Computing\", \"credits\": 4, \"faculty\": \"Dr. Simran Kaur\", \"attendance_pct\": 88.5, \"progress_pct\": 70}, {\"id\": \"e0aef16a-85b7-5f22-bf77-de22cda02f31\", \"code\": \"CS-803\", \"name\": \"Cyber Forensics & Information Security\", \"credits\": 3, \"faculty\": \"Dr. Amitoj Singh\", \"attendance_pct\": 85.0, \"progress_pct\": 66}, {\"id\": \"9270f111-b3f8-5ae0-800c-dd341eb51e11\", \"code\": \"CS-804\", \"name\": \"Major Project & Viva Defense\", \"credits\": 8, \"faculty\": \"Dr. Hardeep Singh\", \"attendance_pct\": 92.4, \"progress_pct\": 85}, {\"id\": \"b6084a49-2a70-5f9e-8b5b-e7332d376f9f\", \"code\": \"CS-805\", \"name\": \"Industrial Training & Seminar\", \"credits\": 2, \"faculty\": \"Prof. Navjot Kaur\", \"attendance_pct\": 95.0, \"progress_pct\": 90}]")

INITIAL_TIMETABLE = json.loads("[{\"id\": \"baee0aa1-8526-5bfb-a515-a34d355108b8\", \"day\": \"Monday\", \"day_index\": 1, \"start\": \"09:00\", \"end\": \"10:00\", \"subject\": \"Machine Learning\", \"code\": \"CS-801\", \"room\": \"CS-101\", \"faculty\": \"Prof. Rajneesh Kumar\", \"kind\": \"Lecture\"}, {\"id\": \"c32f6306-dfa3-5008-9bcc-cd858888a033\", \"day\": \"Monday\", \"day_index\": 1, \"start\": \"10:00\", \"end\": \"11:00\", \"subject\": \"Cloud Computing\", \"code\": \"CS-802\", \"room\": \"CS-102\", \"faculty\": \"Dr. Simran Kaur\", \"kind\": \"Lecture\"}, {\"id\": \"0752229f-2bce-55c6-a386-cfb211746f76\", \"day\": \"Monday\", \"day_index\": 1, \"start\": \"11:15\", \"end\": \"12:15\", \"subject\": \"Cyber Forensics & Information Security\", \"code\": \"CS-803\", \"room\": \"CS-103\", \"faculty\": \"Dr. Amitoj Singh\", \"kind\": \"Lecture\"}, {\"id\": \"a7e766e2-fb98-532a-88d8-1b68b756ca2b\", \"day\": \"Monday\", \"day_index\": 1, \"start\": \"14:00\", \"end\": \"17:00\", \"subject\": \"Major Project & Viva Defense\", \"code\": \"CS-804\", \"room\": \"Project Lab-1\", \"faculty\": \"Dr. Hardeep Singh\", \"kind\": \"Lab\"}, {\"id\": \"17ca1293-a9dd-5335-939c-99ceee390464\", \"day\": \"Tuesday\", \"day_index\": 2, \"start\": \"09:00\", \"end\": \"10:00\", \"subject\": \"Cloud Computing\", \"code\": \"CS-802\", \"room\": \"Cloud Lab\", \"faculty\": \"Dr. Simran Kaur\", \"kind\": \"Lab\"}, {\"id\": \"f97379c8-1559-5cea-9650-6cfb71a61ec6\", \"day\": \"Tuesday\", \"day_index\": 2, \"start\": \"10:00\", \"end\": \"11:00\", \"subject\": \"Machine Learning\", \"code\": \"CS-801\", \"room\": \"CS-101\", \"faculty\": \"Prof. Rajneesh Kumar\", \"kind\": \"Tutorial\"}, {\"id\": \"21cd4de7-c34c-5432-b950-25b1b56b20a2\", \"day\": \"Tuesday\", \"day_index\": 2, \"start\": \"12:15\", \"end\": \"13:15\", \"subject\": \"Industrial Training & Seminar\", \"code\": \"CS-805\", \"room\": \"Seminar Hall B\", \"faculty\": \"Prof. Navjot Kaur\", \"kind\": \"Seminar\"}, {\"id\": \"fd706054-df08-5e30-9f9b-ee0fc5901f06\", \"day\": \"Wednesday\", \"day_index\": 3, \"start\": \"09:00\", \"end\": \"10:00\", \"subject\": \"Cyber Forensics & Information Security\", \"code\": \"CS-803\", \"room\": \"CS-103\", \"faculty\": \"Dr. Amitoj Singh\", \"kind\": \"Lecture\"}, {\"id\": \"943f86e0-99aa-58a7-8afd-ddeb295c770e\", \"day\": \"Wednesday\", \"day_index\": 3, \"start\": \"10:00\", \"end\": \"11:00\", \"subject\": \"Machine Learning\", \"code\": \"CS-801\", \"room\": \"CS-101\", \"faculty\": \"Prof. Rajneesh Kumar\", \"kind\": \"Lecture\"}, {\"id\": \"a1aed09f-b066-547b-a841-456ad9cad47d\", \"day\": \"Wednesday\", \"day_index\": 3, \"start\": \"11:15\", \"end\": \"13:15\", \"subject\": \"Cloud Computing\", \"code\": \"CS-802\", \"room\": \"Cloud Lab\", \"faculty\": \"Dr. Simran Kaur\", \"kind\": \"Lab\"}, {\"id\": \"93b89a06-d3f2-527b-bbd5-05a7d3696707\", \"day\": \"Thursday\", \"day_index\": 4, \"start\": \"09:00\", \"end\": \"10:00\", \"subject\": \"Machine Learning\", \"code\": \"CS-801\", \"room\": \"CS-101\", \"faculty\": \"Prof. Rajneesh Kumar\", \"kind\": \"Lecture\"}, {\"id\": \"d78e945f-0fc2-5f8c-8c72-0e6a1fe6d7f0\", \"day\": \"Thursday\", \"day_index\": 4, \"start\": \"10:00\", \"end\": \"11:00\", \"subject\": \"Cyber Forensics & Information Security\", \"code\": \"CS-803\", \"room\": \"CS-103\", \"faculty\": \"Dr. Amitoj Singh\", \"kind\": \"Tutorial\"}, {\"id\": \"5605beaf-bd1e-5ae5-80b9-308364a04ebd\", \"day\": \"Thursday\", \"day_index\": 4, \"start\": \"14:00\", \"end\": \"17:00\", \"subject\": \"Major Project & Viva Defense\", \"code\": \"CS-804\", \"room\": \"Project Lab-1\", \"faculty\": \"Dr. Hardeep Singh\", \"kind\": \"Lab\"}, {\"id\": \"ed71bf35-a689-570c-8c4e-2e8263562b2f\", \"day\": \"Friday\", \"day_index\": 5, \"start\": \"09:00\", \"end\": \"10:00\", \"subject\": \"Cloud Computing\", \"code\": \"CS-802\", \"room\": \"CS-102\", \"faculty\": \"Dr. Simran Kaur\", \"kind\": \"Lecture\"}, {\"id\": \"9ee1ef74-21b6-5d6f-a18b-a2f6604f48c3\", \"day\": \"Friday\", \"day_index\": 5, \"start\": \"10:00\", \"end\": \"11:00\", \"subject\": \"Machine Learning\", \"code\": \"CS-801\", \"room\": \"AI Lab\", \"faculty\": \"Prof. Rajneesh Kumar\", \"kind\": \"Lab\"}, {\"id\": \"cc0c353e-f705-5744-a8fc-5a5991c310cf\", \"day\": \"Friday\", \"day_index\": 5, \"start\": \"11:15\", \"end\": \"12:15\", \"subject\": \"Industrial Training & Seminar\", \"code\": \"CS-805\", \"room\": \"CS-104\", \"faculty\": \"Prof. Navjot Kaur\", \"kind\": \"Lecture\"}]")

INITIAL_ASSIGNMENTS = json.loads("[{\"id\": \"8a71bf62-a55e-58e3-9730-1b69276e141d\", \"title\": \"Major Project \\u2014 Mid-Semester Report (Chapter 3)\", \"code\": \"CS-804\", \"subject\": \"Major Project & Viva Defense\", \"due\": \"2026-11-01T23:59:00+05:30\", \"status\": \"graded\", \"marks\": 92, \"submitted_at\": \"2026-11-01T18:40:00+05:30\"}, {\"id\": \"8a5ecb8c-0ae0-57e8-b024-06a7e2247f5b\", \"title\": \"Cyber Forensics \\u2014 Cryptanalysis Assignment (Caesar & Vigen\\u00e8re)\", \"code\": \"CS-803\", \"subject\": \"Cyber Forensics & Information Security\", \"due\": \"2026-11-06T23:59:00+05:30\", \"status\": \"submitted\", \"marks\": null, \"submitted_at\": \"2026-11-06T20:15:00+05:30\"}, {\"id\": \"dadca521-c269-58da-adc6-0f771f5fa5c1\", \"title\": \"Machine Learning \\u2014 Week 8 Practical File (Regression & Clustering)\", \"code\": \"CS-801\", \"subject\": \"Machine Learning\", \"due\": \"2026-11-21T23:59:00+05:30\", \"status\": \"pending\", \"marks\": null, \"submitted_at\": null}, {\"id\": \"164940d7-1e30-5c19-a6b0-7934df009bd0\", \"title\": \"Cloud Computing \\u2014 AWS EC2 & S3 Lab Record\", \"code\": \"CS-802\", \"subject\": \"Cloud Computing\", \"due\": \"2026-11-25T23:59:00+05:30\", \"status\": \"pending\", \"marks\": null, \"submitted_at\": null}]")

INITIAL_RESOURCES = json.loads('[{"id": "846d7dff-70ba-5595-82ce-b4961a74c6ad", "title": "Academic Calendar 2025-26 (Even Semester)", "kind": "Calendar", "subject": "General", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "819e5f44-71d3-5482-b4c0-db2a097a81ed", "title": "Anti-Ragging Guidelines & Helpline Booklet", "kind": "Policy", "subject": "Student Welfare", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "b19eb9f6-7162-5f46-bced-d128ad64520d", "title": "B.Tech CSE 8th Semester Syllabus (CS-801–805)", "kind": "Syllabus", "subject": "Academics", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "b41c3b0b-0800-5534-b743-370d24ef0ac6", "title": "Cloud Computing Practical Workbook (CS-802)", "kind": "Lab Manual", "subject": "CS-802", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "a3dde6ee-b9ba-51fb-9d61-2e848cda235f", "title": "Digital LMS — Course Material & Recordings", "kind": "Link", "subject": "General", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "b109b25d-c850-51e3-be87-26bb7a8b79cd", "title": "MRSPTU ERP Student Login Portal", "kind": "Link", "subject": "General", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "991ee65f-b75e-50dc-b391-5a241fca5ae5", "title": "Machine Learning Lab Manual (CS-801)", "kind": "Lab Manual", "subject": "CS-801", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}, {"id": "67fb951b-2f45-5b94-8a54-a6b4d924c050", "title": "Previous Year Question Papers — 8th Sem CSE", "kind": "Previous Paper", "subject": "Examinations", "url": "", "description": "", "created_at": "2026-10-28T09:00:00+05:30"}]')
LEGACY_RESOURCE_URLS = {
    '846d7dff-70ba-5595-82ce-b4961a74c6ad': 'https://www.mrsptu.ac.in/calendar/even-sem-2025-26.pdf',
    '819e5f44-71d3-5482-b4c0-db2a097a81ed': 'https://www.mrsptu.ac.in/welfare/anti-ragging.pdf',
    'b19eb9f6-7162-5f46-bced-d128ad64520d': 'https://www.mrsptu.ac.in/syllabus/btech-cse-8th-sem.pdf',
    'b41c3b0b-0800-5534-b743-370d24ef0ac6': 'https://www.mrsptu.ac.in/labs/cloud-workbook.pdf',
    'a3dde6ee-b9ba-51fb-9d61-2e848cda235f': 'https://lms.mrsptu.ac.in',
    'b109b25d-c850-51e3-be87-26bb7a8b79cd': 'https://erp.mrsptu.ac.in',
    '991ee65f-b75e-50dc-b391-5a241fca5ae5': 'https://www.mrsptu.ac.in/labs/ml-lab-manual.pdf',
    '67fb951b-2f45-5b94-8a54-a6b4d924c050': 'https://www.mrsptu.ac.in/exams/pyq-cse-8th.pdf',
}

SAMPLE_PDF_URL = "/documents/sample.pdf"
CALENDAR_RESOURCE_ID = "846d7dff-70ba-5595-82ce-b4961a74c6ad"
CALENDAR_RESOURCE_TITLE = "Academic Calendar 2026-27"
CALENDAR_PDF_URL = "/documents/academic-calendar-2026-27.pdf"
SYLLABUS_RESOURCE_ID = "b19eb9f6-7162-5f46-bced-d128ad64520d"
SYLLABUS_PDF_URL = "/documents/btech-cse-syllabus-2022-onwards.pdf"
PYQ_RESOURCE_ID = "67fb951b-2f45-5b94-8a54-a6b4d924c050"
PYQ_PDF_URL = "/documents/internet-of-things-8th-may-2024.pdf"
PDF_RESOURCE_KINDS = frozenset({"Calendar", "Policy", "Syllabus", "Lab Manual", "Previous Paper"})

RESOURCE_DESCRIPTIONS = {
    "Academic Calendar 2026-27": "Officially notified academic calendar covering session dates, mid-semester tests, end-semester examinations, and vacation periods for 2026-27.",
    "Anti-Ragging Guidelines & Helpline Booklet": "Guidelines, reporting channels, helpline contacts, and student protections related to ragging prevention.",
    "B.Tech CSE 8th Semester Syllabus (CS-801–805)": "Official B.Tech CSE syllabus for the 2022 batch onwards, covering semesters 1–8 with revised course outcomes and program outcomes.",
    "Cloud Computing Practical Workbook (CS-802)": "Practical exercises, lab objectives, and submission guidance for CS-802 Cloud Computing.",
    "Machine Learning Lab Manual (CS-801)": "Experiments, algorithms, datasets, and practical assessment guidance for CS-801 Machine Learning.",
    "Previous Year Question Papers — 8th Sem CSE": "Internet of Things question paper for the 8th-semester examination held in May 2024.",
}

def resource_description(title: str) -> str:
    return RESOURCE_DESCRIPTIONS.get(title, "Information regarding this resource.")


# Presentation-safe dates for the demo account. These records are updated by ID
# during startup so a deployed database does not keep showing expired November
# events after the project demo date has moved on. Admin-created records are not
# touched because only the original seeded IDs are included here.
CURRENT_DEMO_NOTICES = {
    "c748ba19-72f1-467d-9deb-dce370d5a938": {
        "title": "Guest Lecture on Quantum Computing — 16 December",
        "body": "Join us on Wednesday, 16 December at 11:00 AM in the CS Auditorium for a guest lecture on quantum computing and its research applications.",
        "created_at": "2026-12-14T08:00:00+05:30",
    },
    "0a041ed7-cc3f-590a-972d-78db4e5f3fb7": {
        "title": "Hands-on Workshop: Deep Learning with PyTorch",
        "body": "The CSI Student Chapter is organizing a hands-on PyTorch workshop on Friday, 18 December at 10:00 AM in the AI Lab. Bring your laptop; seats are limited to 40.",
        "created_at": "2026-12-13T10:00:00+05:30",
    },
    "0a8c109e-5fd0-5286-8efc-ccb3b4a6464f": {
        "title": "Major Project Viva Voce — Panel Allotment & Reporting Time",
        "body": "Panel B reporting is on Monday, 21 December at 9:30 AM. Amanpreet Singh (2021CSE084) should bring two printed copies of the final report. The presentation slot is 15 minutes followed by a 10-minute question round.",
        "created_at": "2026-12-12T09:00:00+05:30",
    },
    "7b5ce0df-318b-52ef-aeb8-e0c8b3d56613": {
        "title": "Mid-Semester Examination Schedule — 8th Semester",
        "body": "The mid-semester examinations are scheduled as follows: CS-801 Machine Learning — 5 January 2027, 10:00 AM, Exam Hall 1; CS-802 Cloud Computing — 7 January 2027, 10:00 AM, Exam Hall 1; CS-803 Cyber Forensics — 9 January 2027, 2:00 PM, Exam Hall 2. Carry your admit card and university I-card.",
        "created_at": "2026-12-11T10:00:00+05:30",
    },
    "90246dcb-363e-54fa-948b-edcc1020aa04": {
        "title": "TCS NQT Campus Drive — Registration Open",
        "body": "TCS NQT registration is open for final-year CSE students with CGPA ≥ 7.0. Submit the confirmation copy to the Training & Placement Cell by Friday, 18 December at 4:00 PM. The online test will be held in the last week of December.",
        "created_at": "2026-12-10T11:00:00+05:30",
    },
    "3da19d2b-5c91-582a-8258-ce000f4ef08a": {
        "title": "Hostel Fee Payment Window — Even Semester",
        "body": "The even-semester hostel fee payment window is open until 31 December through the MRSPTU ERP portal. Students facing payment issues can contact the hostel office between 10:00 AM and 4:00 PM on working days.",
        "created_at": "2026-12-09T10:00:00+05:30",
    },
    "ff65ca85-b1de-5426-9802-1eaa35c3488f": {
        "title": "Annual Athletics Meet 2026 — Registrations Close 20 December",
        "body": "Registrations for the Annual Athletics Meet close on Sunday, 20 December. Events include 100m, 200m, 400m, relay, long jump and shot put. Medical fitness certificates are mandatory for track events.",
        "created_at": "2026-12-08T12:00:00+05:30",
    },
}

CURRENT_DEMO_EVENTS = {
    "61fda302-ef5c-566d-a885-70bb910c095a": "2026-12-15T10:00:00+05:30",
    "0b4fa307-fc14-5551-8d07-d034eeb3915a": "2026-12-19T09:00:00+05:30",
    "201ead7c-f281-5c82-8c78-7d28089e9c2b": "2026-12-22T10:00:00+05:30",
    "3f202178-5178-5dd9-8b09-dde0da9012b8": "2026-12-26T11:00:00+05:30",
    "a9f4017c-076f-5cb1-b751-ec7a95eafe12": "2026-12-30T17:00:00+05:30",
}

DEMO_DATE_MIGRATION_ID = "demo-content-refresh-2026-12-14-v2"

CURRENT_DEMO_SUPPORT = {
    "9ca16b18-9d43-469d-ba5d-b6cc38e04fe6": {
        "created_at": "2026-12-11T09:00:00+05:30",
        "updates": [
            {"status": "pending", "note": "Request received at the CSE department helpdesk.", "at": "2026-12-11T09:00:00+05:30", "by": "System"},
            {"status": "resolved", "note": "Technician replaced the HDMI cable and tested the projector.", "at": "2026-12-11T09:25:00+05:30", "by": "Dr. Hardeep Singh"},
        ],
    },
    "cf9fd7dd-4726-51b8-9a64-b23fe39d2033": {
        "created_at": "2026-12-13T12:00:00+05:30",
        "description": "My mid-semester exam form shows CS-805 as my elective instead of CS-803. Please correct it before hall tickets are printed.",
        "updates": [{"status": "pending", "note": "Request received at the CSE department helpdesk.", "at": "2026-12-13T12:00:00+05:30", "by": "System"}],
    },
    "357e08e4-ff87-55c3-a7cb-f6af68272851": {
        "created_at": "2026-12-12T10:00:00+05:30",
        "description": "Wi-Fi in the CS Lab Complex disconnects during cloud lab sessions, especially in Rooms CS-101 and CS-102.",
        "updates": [
            {"status": "pending", "note": "Request received at the CSE department helpdesk.", "at": "2026-12-12T10:00:00+05:30", "by": "System"},
            {"status": "in_review", "note": "Escalated to the network cell; router replacement is scheduled for 15 December.", "at": "2026-12-12T15:00:00+05:30", "by": "Dr. Hardeep Singh"},
        ],
    },
    "66157820-cfd7-5221-b6d4-bec638777082": {
        "created_at": "2026-12-10T11:00:00+05:30",
        "updates": [
            {"status": "pending", "note": "Request received at the CSE department helpdesk.", "at": "2026-12-10T11:00:00+05:30", "by": "System"},
            {"status": "resolved", "note": "Fine waived as a one-time courtesy. No dues pending.", "at": "2026-12-10T16:00:00+05:30", "by": "Dr. Hardeep Singh"},
        ],
    },
}

CURRENT_DEMO_ASSIGNMENTS = {
    "dadca521-c269-58da-adc6-0f771f5fa5c1": "2026-12-17T23:59:00+05:30",
    "164940d7-1e30-5c19-a6b0-7934df009bd0": "2026-12-20T23:59:00+05:30",
}


async def refresh_demo_dates(force: bool = False):
    """Apply the showcase refresh once without overwriting later admin edits."""
    migrations = db.get_collection("seed_migrations")
    if not force and await migrations.find_one({"id": DEMO_DATE_MIGRATION_ID}):
        return
    for record_id, values in CURRENT_DEMO_NOTICES.items():
        await db.notices.update_one({"id": record_id}, {"$set": values})
    for record_id, date in CURRENT_DEMO_EVENTS.items():
        await db.events.update_one({"id": record_id}, {"$set": {"date": date}})
    for record_id, due in CURRENT_DEMO_ASSIGNMENTS.items():
        await db.assignments.update_one({"id": record_id}, {"$set": {"due": due}})
    for record_id, values in CURRENT_DEMO_SUPPORT.items():
        await db.support_tickets.update_one({"id": record_id}, {"$set": values})
    await migrations.insert_one({"id": DEMO_DATE_MIGRATION_ID, "applied_at": "2026-12-14T08:00:00+05:30"})

for resource in INITIAL_RESOURCES:
    if resource.get("kind") in PDF_RESOURCE_KINDS:
        if resource["id"] == CALENDAR_RESOURCE_ID:
            resource["title"] = CALENDAR_RESOURCE_TITLE
            resource["url"] = CALENDAR_PDF_URL
        elif resource["id"] == SYLLABUS_RESOURCE_ID:
            resource["url"] = SYLLABUS_PDF_URL
        elif resource["id"] == PYQ_RESOURCE_ID:
            resource["url"] = PYQ_PDF_URL
        else:
            resource["url"] = SAMPLE_PDF_URL
        resource["description"] = resource_description(resource["title"])

INITIAL_NOTICES = json.loads("[{\"id\": \"c748ba19-72f1-467d-9deb-dce370d5a938\", \"title\": \"Guest Lecture on Quantum Computing\", \"category\": \"Academic\", \"body\": \"Friday 11 AM, CS Auditorium.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-07T16:00:34.123696+05:30\"}, {\"id\": \"0a041ed7-cc3f-590a-972d-78db4e5f3fb7\", \"title\": \"Hands-on Workshop: Deep Learning with PyTorch (CSI Chapter)\", \"category\": \"Academic\", \"body\": \"The CSI Student Chapter is organizing a hands-on PyTorch workshop this Saturday, 10:00 AM in the AI Lab. Topics: tensors, autograd, training loops and deploying a small CNN. Bring your laptops; GPU instances will be provided. Limited to 40 seats \\u2014 register through the Events section of CampusConnect.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-07T08:00:00+05:30\"}, {\"id\": \"0a8c109e-5fd0-5286-8efc-ccb3b4a6464f\", \"title\": \"Major Project Viva Voce \\u2014 Panel Allotment & Reporting Time\", \"category\": \"Viva Voce\", \"body\": \"Panel allotment for the Major Project viva voce is now published on the department notice board. Amanpreet Singh (2021CSE084) is allotted Panel B, reporting 9:30 AM sharp with two printed copies of the final report. Presentation slot: 15 minutes, followed by a 10-minute question round. Demo setup must be ready 30 minutes before the slot.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-06T09:00:00+05:30\"}, {\"id\": \"7b5ce0df-318b-52ef-aeb8-e0c8b3d56613\", \"title\": \"Mid-Semester Examination Schedule \\u2014 8th Semester\", \"category\": \"Examination\", \"body\": \"The mid-semester examinations for the 8th semester begin next Monday. CS-801 Machine Learning (10 Mar, 10:00 AM, Exam Hall 1), CS-802 Cloud Computing (12 Mar, 10:00 AM, Exam Hall 1), CS-803 Cyber Forensics (14 Mar, 2:00 PM, Exam Hall 2). Students must carry their admit cards and university I-cards. No electronic devices are permitted inside the examination halls.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-05T10:00:00+05:30\"}, {\"id\": \"90246dcb-363e-54fa-948b-edcc1020aa04\", \"title\": \"TCS NQT Campus Drive \\u2014 Registration Open (CSE Final Year)\", \"category\": \"Placement\", \"body\": \"TCS NQT campus drive registrations are open for final-year CSE students with CGPA >= 7.0. Register on the TCS NextStep portal and submit the confirmation copy to the Training & Placement Cell by Friday, 4:00 PM. The online test is scheduled for the last week of this month at the university computing centre.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-04T11:00:00+05:30\"}, {\"id\": \"3da19d2b-5c91-582a-8258-ce000f4ef08a\", \"title\": \"Hostel Fee Payment Window \\u2014 Even Semester\", \"category\": \"Hostel\", \"body\": \"The even-semester hostel fee payment window is open until the end of this month via the MRSPTU ERP portal. Late payment attracts a \\u20b9100/day penalty after the deadline. Students facing payment issues may contact the hostel office (Room H-104) between 10:00 AM and 4:00 PM on working days.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-11-02T10:00:00+05:30\"}, {\"id\": \"ff65ca85-b1de-5426-9802-1eaa35c3488f\", \"title\": \"Annual Athletics Meet 2026 \\u2014 Registrations Close Friday\", \"category\": \"Sports\", \"body\": \"Registrations for the Annual Athletics Meet close this Friday. Events: 100m, 200m, 400m, relay, long jump and shot put. Register with your class representative or at the Sports Office. NCC/NSS volunteers will receive participation credit. Medical fitness certificates are mandatory for track events.\", \"author\": \"Dr. Hardeep Singh\", \"published\": true, \"created_at\": \"2026-10-31T12:00:00+05:30\"}]")

INITIAL_EVENTS = json.loads("[{\"id\": \"61fda302-ef5c-566d-a885-70bb910c095a\", \"title\": \"CodeSprint 5.0 \\u2014 Competitive Programming Contest\", \"club\": \"Coding Club\", \"category\": \"Technical\", \"description\": \"Three-hour ICPC-style contest with six problems. Past editions saw 70+ teams from across the university. Standings and editorials will be published after the contest.\", \"venue\": \"CS Lab Complex\", \"date\": \"2026-11-03T10:00:00+05:30\", \"capacity\": 80}, {\"id\": \"0b4fa307-fc14-5551-8d07-d034eeb3915a\", \"title\": \"HackMRSPTU 2026 \\u2014 24-Hour Hackathon\", \"club\": \"Coding Club\", \"category\": \"Technical\", \"description\": \"Build a working prototype in 24 hours around the theme 'Digital Campus'. Team size 2-4, mentor rounds every 6 hours, prizes worth \\u20b925,000. meals & snacks included.\", \"venue\": \"Seminar Hall A + Online\", \"date\": \"2026-11-21T09:00:00+05:30\", \"capacity\": 150}, {\"id\": \"201ead7c-f281-5c82-8c78-7d28089e9c2b\", \"title\": \"Line-Follower Robotics Workshop\", \"club\": \"Robotics Club\", \"category\": \"Workshop\", \"description\": \"Learn sensor calibration, PID control and chassis assembly on the club's Arduino kits. Each team gets a practice track session before the mini-contest at the end.\", \"venue\": \"Robotics Lab, CS Block\", \"date\": \"2026-11-24T10:00:00+05:30\", \"capacity\": 60}, {\"id\": \"3f202178-5178-5dd9-8b09-dde0da9012b8\", \"title\": \"Tech Talk: GenAI in Production Systems\", \"club\": \"CSI Student Chapter\", \"category\": \"Seminar\", \"description\": \"Alumni speaker Er. Rohan Gupta (Cloud Engineer, Bengaluru) on shipping LLM-powered features \\u2014 prompt design, latency budgets, guardrails and cost control, with a live Q&A.\", \"venue\": \"CS Auditorium\", \"date\": \"2026-11-27T11:00:00+05:30\", \"capacity\": 120}, {\"id\": \"a9f4017c-076f-5cb1-b751-ec7a95eafe12\", \"title\": \"ISTE Annual Cultural Evening\", \"club\": \"ISTE Club\", \"category\": \"Cultural\", \"description\": \"An evening of music, bhangra, drama and the freshers' showcase, followed by the annual club awards. Open to all students with a valid I-card; faculty families welcome.\", \"venue\": \"Open Air Theatre\", \"date\": \"2026-12-01T17:00:00+05:30\", \"capacity\": 300}]")

INITIAL_SUPPORT = json.loads("[{\"id\": \"9ca16b18-9d43-469d-ba5d-b6cc38e04fe6\", \"student_id\": \"7f769313-537d-552f-9e77-5b315efb2559\", \"student_name\": \"Amanpreet Singh\", \"roll_no\": \"2021CSE084\", \"category\": \"IT & Network\", \"subject\": \"Projector not working in CS-102\", \"priority\": \"Medium\", \"description\": \"The projector in CS-102 shows no signal since Monday.\", \"status\": \"resolved\", \"created_at\": \"2026-11-07T16:00:27.917839+05:30\", \"updates\": [{\"status\": \"pending\", \"note\": \"Request received at the CSE department helpdesk.\", \"at\": \"2026-11-07T16:00:27.917853+05:30\", \"by\": \"System\"}, {\"status\": \"resolved\", \"note\": \"Technician replaced the HDMI cable.\", \"at\": \"2026-11-07T16:00:33.223860+05:30\", \"by\": \"Dr. Hardeep Singh\"}]}, {\"id\": \"cf9fd7dd-4726-51b8-9a64-b23fe39d2033\", \"student_id\": \"7f769313-537d-552f-9e77-5b315efb2559\", \"student_name\": \"Amanpreet Singh\", \"roll_no\": \"2021CSE084\", \"category\": \"Examination\", \"subject\": \"Exam form correction \\u2014 wrong elective shown\", \"priority\": \"Medium\", \"description\": \"My mid-semester exam form shows CS-805 as my elective instead of CS-803. Please correct it before the hall tickets are printed. Roll No: 2021CSE084.\", \"status\": \"pending\", \"created_at\": \"2026-11-06T12:00:00+05:30\", \"updates\": [{\"status\": \"pending\", \"note\": \"Request received at the CSE department helpdesk.\", \"at\": \"2026-11-06T12:00:00+05:30\", \"by\": \"System\"}]}, {\"id\": \"357e08e4-ff87-55c3-a7cb-f6af68272851\", \"student_id\": \"7f769313-537d-552f-9e77-5b315efb2559\", \"student_name\": \"Amanpreet Singh\", \"roll_no\": \"2021CSE084\", \"category\": \"IT & Network\", \"subject\": \"Wi-Fi connectivity drops in CS Lab Complex\", \"priority\": \"High\", \"description\": \"The Wi-Fi in the CS Lab Complex keeps disconnecting every few minutes, which breaks the cloud lab sessions. It has been happening for three days now, mostly in Rooms CS-101 and CS-102.\", \"status\": \"in_review\", \"created_at\": \"2026-11-05T10:00:00+05:30\", \"updates\": [{\"status\": \"pending\", \"note\": \"Request received at the CSE department helpdesk.\", \"at\": \"2026-11-05T10:00:00+05:30\", \"by\": \"System\"}, {\"status\": \"in_review\", \"note\": \"Escalated to the network cell; router replacement scheduled for tomorrow.\", \"at\": \"2026-11-05T15:00:00+05:30\", \"by\": \"Dr. Hardeep Singh\"}]}, {\"id\": \"66157820-cfd7-5221-b6d4-bec638777082\", \"student_id\": \"7f769313-537d-552f-9e77-5b315efb2559\", \"student_name\": \"Amanpreet Singh\", \"roll_no\": \"2021CSE084\", \"category\": \"Library\", \"subject\": \"Library late-return fine waived request\", \"priority\": \"Low\", \"description\": \"A book was returned two days late because of a medical leave (certificate attached in hard copy at the library desk). Requesting a one-time waiver of the \\u20b920 fine.\", \"status\": \"resolved\", \"created_at\": \"2026-10-30T11:00:00+05:30\", \"updates\": [{\"status\": \"pending\", \"note\": \"Request received at the CSE department helpdesk.\", \"at\": \"2026-10-30T11:00:00+05:30\", \"by\": \"System\"}, {\"status\": \"in_review\", \"note\": \"Verified with the library counter; medical certificate confirmed.\", \"at\": \"2026-10-31T14:00:00+05:30\", \"by\": \"Dr. Hardeep Singh\"}, {\"status\": \"resolved\", \"note\": \"Fine waived as a one-time courtesy. No dues pending.\", \"at\": \"2026-10-31T16:00:00+05:30\", \"by\": \"Dr. Hardeep Singh\"}]}]")

async def seed_database(force: bool = False):
    """Idempotently seed demo accounts and initial departmental data."""
    user_count = await db.users.count_documents({})
    # Add the active flag without changing existing account state.
    all_users = await db.users.find().to_list(10000)
    for existing in all_users:
        updates = {}
        if "is_active" not in existing:
            updates["is_active"] = True
        if existing.get("role") == "admin":
            updates["role"] = "faculty"
        if updates:
            await db.users.update_one({"id": existing["id"]}, {"$set": updates})
    # Bootstrap is intentionally environment-only and never overwrites credentials.
    bootstrap_password = os.getenv("SITE_ADMIN_BOOTSTRAP_PASSWORD")
    if bootstrap_password:
        site_admin = await db.users.find_one({"email": "admin@gmail.com"})
        if not site_admin:
            await db.users.insert_one({
                "id": "site-admin-initial", "name": "Site Admin", "email": "admin@gmail.com",
                "password_hash": hash_password(bootstrap_password), "role": "site_admin",
                "roll_no": "", "branch": "", "semester": "", "batch": "", "cgpa": "",
                "attendance": "", "designation": "", "is_active": True,
            })
        else:
            updates = {"role": "site_admin", "is_active": site_admin.get("is_active", True)}
            await db.users.update_one({"id": site_admin["id"]}, {"$set": updates})
    # Migrate the demo account credentials in place without replacing user data.
    await db.users.update_one(
        {"id": "7f769313-537d-552f-9e77-5b315efb2559"},
        {"$set": {"email": "aman@gmail.com", "password_hash": hash_password("aman123")}},
    )
    await db.users.update_one(
        {"id": "a2d35653-e0be-54d3-867d-4787e6d7cd1f"},
        {"$set": {"email": "hod@gmail.com", "role": "faculty"}},
    )
    # Retire only the known broken sample URLs. If an admin has already replaced
    # one with a real source, this exact-match migration leaves that link intact.
    for resource_id, old_url in LEGACY_RESOURCE_URLS.items():
        await db.resources.update_one(
            {"id": resource_id, "url": old_url},
            {"$set": {"url": "", "description": ""}},
        )
    # Replace the calendar resource with the uploaded official calendar PDF.
    await db.resources.update_one(
        {"id": CALENDAR_RESOURCE_ID},
        {"$set": {
            "title": CALENDAR_RESOURCE_TITLE,
            "url": CALENDAR_PDF_URL,
            "description": resource_description(CALENDAR_RESOURCE_TITLE),
        }},
    )
    await db.resources.update_one(
        {"id": SYLLABUS_RESOURCE_ID},
        {"$set": {
            "url": SYLLABUS_PDF_URL,
            "description": resource_description("B.Tech CSE 8th Semester Syllabus (CS-801–805)"),
        }},
    )
    await db.resources.update_one(
        {"id": PYQ_RESOURCE_ID},
        {"$set": {
            "url": PYQ_PDF_URL,
            "description": resource_description("Previous Year Question Papers — 8th Sem CSE"),
        }},
    )
    # Attach the shared sample only where a PDF-type resource has no working
    # link. Preserve any real URL that Faculty has already supplied.
    for resource in await db.resources.find().to_list(10000):
        if resource.get("kind") in PDF_RESOURCE_KINDS and resource.get("url") in (None, "", SAMPLE_PDF_URL):
            await db.resources.update_one(
                {"id": resource["id"]},
                {"$set": {
                    "url": SAMPLE_PDF_URL,
                    "description": resource_description(resource.get("title", "resource")),
                }},
            )
    # Apply the dated showcase migration only to an existing seeded database.
    if user_count > 0:
        await refresh_demo_dates()

    if user_count > 0 and not force:
        print("[Seed] Database already seeded. Skipping initial seeding.")
        return

    print("[Seed] Seeding initial users and academic data...")

    # Seed demo student
    await db.users.insert_one({
        "id": "7f769313-537d-552f-9e77-5b315efb2559",
        "name": "Amanpreet Singh",
        "email": "aman@gmail.com",
        "password_hash": hash_password("aman123"),
        "role": "student",
        "is_active": True,
        "roll_no": "2021CSE084",
        "branch": "B.Tech CSE",
        "semester": "8th Semester (Final Year)",
        "batch": "2021-2025",
        "cgpa": "8.74",
        "attendance": "88.5%",
        "designation": "",
    })

    # Seed demo administrator
    await db.users.insert_one({
        "id": "a2d35653-e0be-54d3-867d-4787e6d7cd1f",
        "name": "Dr. Hardeep Singh",
        "email": "hod@gmail.com",
        "password_hash": hash_password("hod123"),
        "role": "faculty",
        "is_active": True,
        "roll_no": "",
        "branch": "Computer Science & Engineering",
        "semester": "",
        "batch": "",
        "cgpa": "",
        "attendance": "",
        "designation": "Head of Department & Viva Examination Coordinator",
    })

    # Seed subjects
    for s in INITIAL_SUBJECTS:
        await db.subjects.insert_one(s)

    # Seed timetable
    for t in INITIAL_TIMETABLE:
        await db.timetable.insert_one(t)

    # Seed assignments
    for a in INITIAL_ASSIGNMENTS:
        await db.assignments.insert_one(a)

    # Seed resources
    for r in INITIAL_RESOURCES:
        await db.resources.insert_one(r)

    # Seed notices
    for n in INITIAL_NOTICES:
        await db.notices.insert_one(n)

    # Seed events
    for e in INITIAL_EVENTS:
        await db.events.insert_one(e)

    # Seed support tickets
    for sup in INITIAL_SUPPORT:
        await db.support_tickets.insert_one(sup)

    await refresh_demo_dates(force=force)
    print("[Seed] Initial database seeding completed successfully.")

if __name__ == "__main__":
    asyncio.run(seed_database(force=True))
