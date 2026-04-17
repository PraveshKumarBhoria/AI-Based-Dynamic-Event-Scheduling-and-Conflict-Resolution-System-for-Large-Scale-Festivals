"""
Seed database with 8 sample users, venues, events, resources, registrations, and a draft schedule.
Run: python seed.py
"""
from datetime import date, datetime, time, timedelta

from app import create_app, db
from app.models import (
    Event,
    EventCategory,
    EventResource,
    NotificationTemplate,
    Registration,
    RegistrationStatus,
    Resource,
    ResourceCategory,
    Role,
    ScheduleSlot,
    ScheduleVersion,
    User,
    Venue,
)


def dur_min(d, st, et):
    return int((datetime.combine(d, et) - datetime.combine(d, st)).total_seconds() // 60)


def seed():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        cats = [
            EventCategory(name="Music", slug="music"),
            EventCategory(name="Workshop", slug="workshop"),
            EventCategory(name="Food", slug="food"),
            EventCategory(name="Arts", slug="arts"),
        ]
        for c in cats:
            db.session.add(c)
        db.session.flush()

        rcats = [
            ResourceCategory(name="Audio"),
            ResourceCategory(name="Furniture"),
            ResourceCategory(name="Staffing"),
            ResourceCategory(name="Power"),
        ]
        for r in rcats:
            db.session.add(r)
        db.session.flush()

        resources = [
            Resource(name="Wireless microphones", category_id=rcats[0].id, quantity_total=24, quantity_available=18),
            Resource(name="LED stage lights", category_id=rcats[0].id, quantity_total=40, quantity_available=30),
            Resource(name="Folding chairs", category_id=rcats[1].id, quantity_total=500, quantity_available=420),
            Resource(name="Security staff (shift)", category_id=rcats[2].id, quantity_total=30, quantity_available=12),
            Resource(name="Portable generators", category_id=rcats[3].id, quantity_total=6, quantity_available=4),
            Resource(name="Projector HD", category_id=rcats[0].id, quantity_total=15, quantity_available=10),
        ]
        for r in resources:
            db.session.add(r)
        db.session.flush()

        venues = [
            Venue(name="Grand Amphitheater", location_description="North grounds, Gate A", capacity=5000, venue_type="outdoor", sound_limit_db=100),
            Venue(name="Hall B — Indoor", location_description="Convention center wing B", capacity=800, venue_type="indoor", sound_limit_db=85),
            Venue(name="Workshop Tent 1", location_description="East village tents", capacity=120, venue_type="mixed"),
            Venue(name="Food Court Plaza", location_description="Central plaza", capacity=2000, venue_type="outdoor"),
            Venue(name="Acoustic Grove", location_description="Shaded grove, south", capacity=400, venue_type="outdoor", sound_limit_db=90),
            Venue(name="Tech Lab", location_description="Hall C second floor", capacity=150, venue_type="indoor"),
            Venue(name="Kids Zone", location_description="Family area west", capacity=300, venue_type="outdoor"),
            Venue(name="VIP Lounge", location_description="Skybridge level 3", capacity=80, venue_type="indoor"),
        ]
        for v in venues:
            db.session.add(v)
        db.session.flush()

        users_data = [
            ("super@fest.local", "superadmin", "Super", "Admin", Role.SUPER_ADMIN.value, "coordinator", "Super123!"),
            ("admin@fest.local", "admin", "Alex", "Rivera", Role.ADMIN.value, "coordinator", "Admin123!"),
            ("coord@fest.local", "coord01", "Jamie", "Chen", Role.COORDINATOR.value, "coordinator", "Coord123!"),
            ("performer@fest.local", "starlight", "Riley", "Nova", Role.PERFORMER.value, "performer", "User12345!"),
            ("volunteer@fest.local", "helper99", "Sam", "Lee", Role.VOLUNTEER.value, "volunteer", "User12345!"),
            ("guest1@fest.local", "guest1", "Morgan", "Blake", Role.ATTENDEE.value, "attendee", "User12345!"),
            ("guest2@fest.local", "guest2", "Taylor", "Kim", Role.ATTENDEE.value, "attendee", "User12345!"),
            ("guest3@fest.local", "guest3", "Jordan", "Patel", Role.ATTENDEE.value, "attendee", "User12345!"),
        ]
        users = []
        for email, uname, fn, ln, role, fest, pw in users_data:
            u = User(
                email=email,
                username=uname,
                first_name=fn,
                last_name=ln,
                phone="+1-555-0100",
                role=role,
                festival_role=fest,
                is_active=True,
                is_verified=True,
            )
            u.set_password(pw)
            db.session.add(u)
            users.append(u)
        db.session.flush()

        base = date.today() + timedelta(days=14)
        events_data = [
            ("Opening Night Concert", "concert", "Headline performance", cats[0].id, venues[0].id, base, time(18, 0), time(21, 30), 4500, 90, "published"),
            ("Indie Stage Session", "concert", "Emerging artists", cats[0].id, venues[4].id, base, time(15, 0), time(17, 0), 350, 70, "published"),
            ("Sound Engineering Workshop", "workshop", "Hands-on mixing", cats[1].id, venues[5].id, base + timedelta(days=1), time(10, 0), time(12, 0), 120, 60, "published"),
            ("Street Food Festival", "food", "Tasting lanes", cats[2].id, venues[3].id, base + timedelta(days=1), time(12, 0), time(20, 0), 1800, 50, "active"),
            ("Contemporary Dance", "arts", "Ensemble performance", cats[3].id, venues[1].id, base + timedelta(days=2), time(19, 0), time(20, 30), 600, 75, "published"),
            ("Family Activities", "arts", "Games and crafts", cats[3].id, venues[6].id, base + timedelta(days=2), time(11, 0), time(14, 0), 280, 40, "pending"),
            ("Acoustic Brunch", "concert", "Morning set", cats[0].id, venues[4].id, base + timedelta(days=3), time(10, 0), time(12, 0), 300, 55, "published"),
            ("VIP Artist Meet", "meet", "Exclusive Q&A", cats[0].id, venues[7].id, base + timedelta(days=3), time(16, 0), time(17, 0), 70, 95, "draft"),
        ]
        ev_rows = []
        for name, et, desc, cid, vid, d, st, eti, cap, pri, stt in events_data:
            dm = dur_min(d, st, eti)
            e = Event(
                name=name,
                event_type=et,
                description=desc,
                category_id=cid,
                venue_id=vid,
                coordinator_user_id=users[2].id,
                event_date=d,
                start_time=st,
                end_time=eti,
                participant_limit=cap,
                priority=pri,
                status=stt,
                duration_minutes=dm,
            )
            db.session.add(e)
            ev_rows.append(e)
        db.session.flush()

        db.session.add_all(
            [
                EventResource(event_id=ev_rows[0].id, resource_id=resources[0].id, quantity=8),
                EventResource(event_id=ev_rows[0].id, resource_id=resources[1].id, quantity=24),
                EventResource(event_id=ev_rows[2].id, resource_id=resources[5].id, quantity=3),
            ]
        )

        regs = [
            (users[7].id, ev_rows[0].id, RegistrationStatus.CONFIRMED.value),
            (users[7].id, ev_rows[2].id, RegistrationStatus.CONFIRMED.value),
            (users[6].id, ev_rows[1].id, RegistrationStatus.CONFIRMED.value),
            (users[6].id, ev_rows[3].id, RegistrationStatus.WAITING.value),
            (users[5].id, ev_rows[4].id, RegistrationStatus.CONFIRMED.value),
            (users[4].id, ev_rows[0].id, RegistrationStatus.CONFIRMED.value),
            (users[3].id, ev_rows[4].id, RegistrationStatus.CONFIRMED.value),
            (users[5].id, ev_rows[6].id, RegistrationStatus.CONFIRMED.value),
        ]
        for uid, eid, st in regs:
            db.session.add(Registration(user_id=uid, event_id=eid, status=st))

        sv = ScheduleVersion(name="Festival 2026 — Draft v1", state="draft")
        db.session.add(sv)
        db.session.flush()

        slot_rows = [
            (ev_rows[0].id, venues[0].id, ev_rows[0].event_date, ev_rows[0].start_time, ev_rows[0].end_time, 0.88),
            (ev_rows[1].id, venues[4].id, ev_rows[1].event_date, ev_rows[1].start_time, ev_rows[1].end_time, 0.82),
            (ev_rows[2].id, venues[5].id, ev_rows[2].event_date, ev_rows[2].start_time, ev_rows[2].end_time, 0.79),
        ]
        for eid, vid, sd, st, en, conf in slot_rows:
            db.session.add(
                ScheduleSlot(version_id=sv.id, event_id=eid, venue_id=vid, slot_date=sd, start_time=st, end_time=en, ml_confidence=conf)
            )

        db.session.add_all(
            [
                NotificationTemplate(name="registration_confirmed", subject="Registration confirmed", body="You are confirmed for {{event}}."),
                NotificationTemplate(name="schedule_update", subject="Schedule updated", body="Your schedule changed — review the app."),
            ]
        )

        db.session.commit()
        print("Seed complete.")
        print("Super admin: super@fest.local / Super123!")
        print("Admin:       admin@fest.local / Admin123!")
        print("User:        guest1@fest.local / User12345!")


if __name__ == "__main__":
    seed()
