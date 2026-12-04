from datetime import datetime,timedelta


def generate_time_slots(start_time,end_time,slot_duration):
    if slot_duration <= 0:
        raise ValueError("Slot duration must be greater than zero")

    if start_time >= end_time:
        raise ValueError("Start time must be before end time")
    slots=[]
    current_time=datetime.combine(datetime.today(),start_time)
    end_datetime=datetime.combine(datetime.today(),end_time)
    
    while current_time + timedelta(minutes=slot_duration) <= end_datetime:
        slot_end=current_time+timedelta(minutes=slot_duration)
        slots.append({
            "start_time":current_time.strftime("%H:%M"),
            "end_time":slot_end.strftime("%H:%M")
        })
        
        current_time=slot_end
        
    return slots