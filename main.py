import time
from maxHeap import MaxHeapPriorityQueue
from incident import Incident
import numpy as np

def create_random_incident():
    """
        incident_id: timestamp - unique
        severity: Follows a Normal Distribution with mean 5.5 and std 2 (Similar to a trauma center)
        distance: Follows a uniform distribution ranging from 1-15 miles
    """
    incident_id = int(time.time())
    severity = round(np.random.normal(5.5, 2), 1)
    distance = round(np.random.uniform(1, 10), 2)
    return Incident(incident_id, severity, distance)

# --- 3. Real-Time Simulation Routine ---

# Simulation Constants (all time values in minutes equivalent to iterations for simulation)
AMBULANCE_NAMES = ['A1', 'A2', 'A3']
INCIDENT_INTERVAL_AVG = 5.0  # Average time between new incidents
AVG_SPEED_FACTOR = 2         # minutes per miles (travel time factor)
PATIENT_TIME_BUFFER = 5     # minutes (loading/unloading/initial care)

SIMULATION_DURATION_MIN = 100 # simulated time

def calculate_busy_time(distance):
    """
    Calculates the estimated duration (in minutes) an ambulance will be busy.
    Formula: (Distance * 2 * SpeedFactor) + Buffer
    """
    return (distance * 2 * AVG_SPEED_FACTOR) + PATIENT_TIME_BUFFER


def run_realtime_simulation():
    pq = MaxHeapPriorityQueue()
    
    ambulances = {name: {'busy': False, 'incident': None, 'etr': 0.0} for name in AMBULANCE_NAMES}
    current_time_min = 0
    
    # Set the first incident time randomly
    next_incident_time_min = np.random.poisson(lam = INCIDENT_INTERVAL_AVG) 
    incident_count = 0
    
    print("="*70)
    print(f" REAL-TIME EMERGENCY DISPATCH SIMULATION ({SIMULATION_DURATION_MIN} min) ")
    print(f" Ambulances: {', '.join(AMBULANCE_NAMES)} | Incident Rate: ~{INCIDENT_INTERVAL_AVG:.1f} min")
    print("="*70)

    # Main simulation loop, advancing by 1 minute increments
    while current_time_min <= SIMULATION_DURATION_MIN:
        
        time_str = f"{int(current_time_min//60):02d}:{int(current_time_min%60):02d}"

        # 1. Incident Generation Check
        if current_time_min >= next_incident_time_min:
            incident_count += 1
            incident = create_random_incident() 
            pq.insert(incident)
            
            print(f"[{time_str}] REPORT RECEIVED: {incident}")
            
            # Set next incident time (randomized for realism)
            next_incident_time_min = current_time_min + np.random.poisson(lam = INCIDENT_INTERVAL_AVG)

        # 2. Ambulance Status Update (Returning)
        # Check for and free up ambulances that have reached their ETR
        for name, amb in ambulances.items():
            if amb['busy'] and current_time_min >= amb['etr']:
                print(f"[{time_str}] AMBULANCE {name}: RETURNED. Incident ID {amb['incident'].id} complete.")
                amb['busy'] = False
                amb['incident'] = None
                amb['etr'] = 0.0

        # 3. Dispatch Logic (Assignment)
        # Find free ambulances
        free_ambulances = [name for name, amb in ambulances.items() if not amb['busy']]
        
        # Check if there is an incident to dispatch AND a free ambulance
        if not pq.is_empty() and free_ambulances:
            # Always extract the highest priority incident (Max-Heap property ensures this)
            max_incident = pq.extract_max() 
            
            # Pick the first available ambulance (simple selection logic)
            dispatcher_choice = free_ambulances[0]
            amb = ambulances[dispatcher_choice]
            
            busy_duration = calculate_busy_time(max_incident.distance)
            
            amb['busy'] = True
            amb['incident'] = max_incident
            amb['etr'] = current_time_min + busy_duration 
            
            print(f"[{time_str}] DISPATCH {dispatcher_choice}: -> Incident ID {max_incident.id} (Score {max_incident.priority_score:.2f}). ETR: {busy_duration:.1f} min.")
            
        # 4. Advance Time
        current_time_min += 1.0 # Advance time by 1 minute

    print("\n--- Simulation End Summary ---")
    print(f"Total incidents generated: {incident_count}")
    
    handled_count = incident_count - len(pq.heap)
    print(f"Total incidents handled: {handled_count}")
    
    if not pq.is_empty():
        print(f"WARNING: {len(pq.heap)} incidents remain unhandled in the queue.")
        # Print the highest remaining priority incident
        print(f"Highest remaining priority: {pq.heap[0] if pq.heap else 'N/A'}")
    else:
        print("All incidents have been cleared or are currently being handled.")


if __name__ == "__main__":
    run_realtime_simulation()