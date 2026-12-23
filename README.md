# Hand-Tracking Angle Detector

A computer vision project that uses live camera input and hand-landmark tracking to estimate finger joint angles in real time, log them to a SQLite database, and stream them to an Arduino to drive servos on a robotic hand.

## Overview

The project converts visual information into geometric measurements, providing a foundation for gesture recognition, human-computer interaction, and vision-controlled robotics. Measurements are logged per session so motion can be analyzed afterwards with SQL.

## Features

- Tracks hand landmarks from live camera input (MediaPipe).
- Calculates finger joint angles from landmark coordinates using vector geometry.
- Calibrates and smooths angles into a 0-180 finger-curl value per finger.
- Sends the five finger values over serial to an Arduino to control servos.
- Logs every frame to a SQLite database for later analysis.

## Technologies

- **Language:** Python, SQL
- **Libraries:** OpenCV, MediaPipe, pySerial, sqlite3
- **Hardware:** Arduino, servo motors
- **Concepts:** Computer vision, landmark detection, vector geometry, serial communication, relational database design

## How It Works

1. Captures frames from a camera.
2. Detects hand landmarks using MediaPipe's hand landmarker model.
3. Extracts the coordinates of the joints for each finger.
4. Calculates angles from the vectors between landmark points.
5. Maps each angle to a calibrated 0-180 value and smooths it to reduce jitter.
6. Sends the values to the Arduino over serial (~30 Hz) to drive the servos.
7. Logs one row per finger per frame to SQLite.

## Data Logging and SQL Analysis

Each run of the script creates a session, and every detected frame is stored as one row per finger.

```sql
sessions(id, started_at, notes)
frames(id, session_id, ts, finger, angle)   -- session_id references sessions(id)
```

The schema is in `schema.sql`. Analysis queries are in `queries.sql` and cover:

- Range of motion per finger
- Average angle per finger per session (JOIN)
- Percentage of time each finger is bent past a threshold
- Fingers above the overall average (HAVING with a subquery)
- Session comparison: duration, frame count, overall range
- Most active finger per session
- Average angle per second over time

Run them all with:

```bash
python run_queries.py
```

=== 1. Range of motion per finger across all sessions ===
finger  min_angle  max_angle  range_of_motion
------  ---------  ---------  ---------------
Thumb   0.0        179.0      179.0          
Index   2.0        179.0      177.0          
Middle  5.0        179.0      174.0          
Ring    9.0        179.0      170.0          
Pinky   9.0        179.0      170.0          

=== 2. Average angle per finger per session ===
session  notes  finger  avg_angle
-------  -----  ------  ---------
1        None   Index   125.7    
1        None   Middle  115.5    
1        None   Pinky   113.1    
1        None   Ring    109.5    
1        None   Thumb   149.3    
2        None   Index   149.9    
2        None   Middle  143.9    
2        None   Pinky   151.8    
2        None   Ring    140.5    
2        None   Thumb   162.5    

=== 3. Percent of time each finger spent bent past 90 ===
finger  pct_time_bent
------  -------------
Index   70.4         
Middle  64.5         
Pinky   63.2         
Ring    61.4         
Thumb   91.0         

=== 4. Average angle only while the finger is bent past 90 ===
finger  avg_when_bent  frames
------  -------------  ------
Index   171.9          1674  
Middle  169.6          1534  
Pinky   166.5          1503  
Ring    165.3          1461  
Thumb   162.0          2165  

=== 5. Fingers whose average is above the overall average of all fingers ===
finger  avg_angle
------  ---------
Index   130.6    
Thumb   152.0    

=== 6. Session comparison: duration, frame count, and overall range ===
session  notes  duration_s  frame_count  overall_range
-------  -----  ----------  -----------  -------------
1        None   80.0        9480         179.0        
2        None   25.2        2410         170.0        

=== 7. Most active finger in each session (largest range of motion) ===
session_id  finger  range_of_motion
----------  ------  ---------------
1           Thumb   179.0          
1           Index   177.0          
1           Middle  174.0          
1           Ring    170.0          
1           Pinky   170.0          
2           Index   170.0          
2           Middle  167.0          
2           Ring    162.0          
2           Pinky   155.0          
2           Thumb   151.0          

=== 8. Average angle per second in the most recent session ===
second  finger  avg_angle
------  ------  ---------
1       Index   170.6    
1       Middle  171.0    
1       Pinky   171.0    
1       Ring    170.4    
1       Thumb   171.0    
2       Index   36.8     
2       Middle  38.3     
2       Pinky   55.5     
2       Ring    45.4     
2       Thumb   141.8    
3       Index   121.6    
3       Middle  120.3    
3       Pinky   125.3    
3       Ring    121.0    
3       Thumb   168.8    
4       Index   107.8    
4       Middle  178.6    
4       Pinky   179.0    
4       Ring    178.4    
4       Thumb   179.0    

## Setup

```bash
pip install opencv-python mediapipe pyserial
```

1. Set your Arduino's serial port in the script (e.g. `COM8`).
2. Run the tracker: `python angles.py` (press **q** to quit and save).
3. Analyze: `python run_queries.py`

## Project Structure

```
schema.sql        database tables
queries.sql       analysis queries
run_queries.py    runs the queries and prints results
```

## Future Improvements

- Add gesture classification (pointing, pinching, making a fist).
- Add data visualization of angles over time.
- Complete integration with the 3D-printed robotic hand.

Developed as a personal project exploring computer vision and the intersection of software, robotics, and human movement.
