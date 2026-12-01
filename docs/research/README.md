# Research Summary

A summary of the research behind the project's design. Full notes are kept in the handwritten research notebook.

## First Conception - 17 October 2026

As a lifelong golfer, the idea came from wanting to improve the swing and figure out the fine margins between a good and a bad shot. Golf is a solo sport, so it is hard to see changes in your swing on the range. Many people spend a lot of money on golf lessons, only to forget the tips and tricks learned. With the advancement of AI and computer vision, the idea was to tackle this problem with an AI swing coach that gives real-time feedback.

### First Idea

1. User films the swing on a tripod.
2. Video is uploaded and body points are tracked.
3. Swing is split into positions: address, top of backswing, impact and finish.
4. App calculates metrics such as hip and shoulder rotation, spine angle, head movement and tempo.
5. An LLM gets the metrics plus a drill library (RAG) and returns feedback.

After the first supervisor meeting, Damien gave pointers on research to help shape the final project design and scope.

## AI Golf: Golf Swing Analysis Tool for Self-Training

Liao, Hwang and Koike (2022), IEEE Access.

### How It Works

1. **Motion synchroniser** - a neural network (TCC) maps each frame into a latent space, so the same moment in two swings lands close together. Dynamic time warping then lines them up.
2. **Discrepancy detector** - after alignment, it measures the distance between the user's frame and the pro's frame. Large distances mark the key moments where the swing differs most.
3. **Motion manipulator** - a decoder generates in-between poses that blend the beginner's and the pro's swing, so the learner can work towards the pro's form.

### Data and Models

- Trained on GolfDB.
- 2D pose from HRNet, lifted to 3D.
- Compared three inputs: raw video, skeleton only, and skeleton with self-attention.

### Results

- Skeleton-based models beat video-based models. Swing classification was over 90%.
- Removing the background helped the video model, because shadows and scenery confused it.

### Learnings

- Use skeleton data, not raw video.
- 3D beats 2D. They had to estimate 3D from 2D, but the Kinect gives 3D depth directly.
- Control the background.
- The output is only visual. It shows where you differ from the pro but not how to fix it.

## DeepSwing

Commercial phone app.

### How It Works

1. Automatic phase detection: setup, backswing, top, downswing, impact and finish.
2. Body and club head tracking in every frame, with a skeleton overlay and club head path.
3. Club and ball speed estimated from video.
4. Coaching features: a swing score, a drill for the biggest fault, a searchable drill library and a ghost pro swing overlay.

### Learnings

- One top fix and one drill is good UX. Don't overload the user.
- Confirms club tracking is possible on the phone.
- The Kinect can be combined with the phone for body and club tracking.

## YOLO

Damien mentioned YOLO in the meeting on 15 October 2026.

### How It Works

YOLO looks at the whole image once, in a single pass through a neural network (a CNN).

- The image is divided into a grid.
- Each grid cell predicts bounding boxes, how confident it is that an object is there, and which class it is.
- Overlapping boxes for the same object are merged, leaving one box per object.
- A single pass makes it fast enough for real-time video.

### Use in This Project

- **Phone camera:** YOLO detects the club head in each frame. Joining the detections gives the club path.
- **Kinect:** handles the body skeleton in 3D using its own depth sensor.

## Twelfth Tee: An Intelligent Mobile System for Personalized Golf Swing Analysis Using Computer Vision and Artificial Intelligence

Zhai and Park (2025). Notes from 20 October 2026.

A mobile app that gives GPT-4 coaching feedback.

### How It Works

- Pose estimation detects four phases: rest, backswing, downswing and follow-through.
- Calculates angles, tempo and balance, and sends them to GPT-4 in a structured prompt.
- GPT-4 returns an assessment, strengths, faults and practice drills.

### Stack

- Flutter app, Flask backend on AWS, Firebase login and Firestore database.

### Learnings

- LLM coaching from pose metrics works and scores close to human coaches.
- Send the LLM numbers, not video. They measured first, then gave GPT-4 structured metrics in the prompt.
- Prioritisation is the LLM's main weakness, so the design ranks faults and leads with one top fault and one drill.

## Web App Over Mobile App - 21 October 2026

Since the phone will be behind the golfer, it makes more sense for the interface to be on the laptop, so the golfer can see results and carry on practising. The laptop and Kinect sit in front of the golfer, and the phone sits on a tripod behind.

The first screen sketches were a live screen (live skeleton, live cues, focus and session list) and a results screen (skeleton replay, down-the-line video with club path, timeline, top fault, swing metrics and drill).

## Final Design - 20 October 2026

Project title: AI Swing Coach: Multi-Sensor Golf Swing Analysis with LLM Coaching Feedback

The project combines:

- Kinect v2 for true 3D body tracking
- Phone camera and YOLO for club tracking
- LLM with RAG over a drill library

### Objectives

1. Capture the swing with both sensors and sync them.
2. Track the body with the Kinect skeleton, cleaned with interpolation and smoothing.
3. Detect the club head with a YOLO model.
4. Detect four swing phases: address, top, impact and finish.
5. Calculate swing metrics: spine angle, hip turn, shoulder turn, sway, head movement, tempo ratio and swing plane.
6. Rank faults by how far each metric is from its target range, and show the top fault first.
7. Generate LLM feedback grounded in the RAG drill library: explanation, cause and one drill.
8. Store sessions and show progress over time.
9. Evaluate accuracy, feedback quality and usability.

### System Design

- **Kinect v2, face-on** - 3D skeleton.
- **Phone, down-the-line** - club head path for swing plane, over-the-top and speed estimate.

Pipeline: sync on impact, clean data, swing phases, metrics, rank faults, LLM coach (with the drill library), app.

### Main Components

1. **Capture service (C#, Kinect SDK 2.0)** - records skeleton frames with timestamps and sends them to the backend as JSON.
2. **Club tracking (Python, YOLO)** - club path tracked through the video.
3. **Analysis engine (Python)** - syncs the two streams on impact (Kinect: hands at their lowest point; phone: audio spike on impact), cleans the data (interpolation and smoothing), detects phases (wrist height), calculates metrics and ranks faults.
4. **AI coach (LLM and RAG)** - a drill library of around 50 drills, tagged by fault and stored as embeddings so similar drills can be looked up. The top faults are used to retrieve matching drills, and the LLM gets the metrics plus the retrieved drills and returns what's wrong, why it matters and one drill.
5. **App** - results with skeleton and club path overlay, top fault and drill, session history and progress charts.

### Technologies

- **Body capture:** Kinect v2 - real 3D skeleton
- **Club capture:** Phone - can capture the club without blur
- **Club detection:** YOLO and Roboflow - proven club detection
- **Analysis:** Python, NumPy, OpenCV, SciPy - standard computer vision and maths libraries
- **Backend API:** FastAPI (Python) - same language as the computer vision and AI code
- **LLM:** Claude API - natural language coaching
- **RAG:** Embeddings and ChromaDB - retrieves verified drills
- **Database:** MySQL - users, sessions, metrics
- **Front end:** React web app - shown on the laptop in front of the golfer
- **Testing:** pytest, API tests, accuracy benchmarks - QA focus, testing on real swings
- **DevOps:** GitHub, Docker, GitHub Actions - version control, CI, deployable demo

## Club Tracking With OpenCV - 12 November 2026

Kinect adapter hasn't arrived yet, so this week is club tracking in the phone video using OpenCV.

### Course

Python for Computer Vision with OpenCV and Deep Learning (Udemy). 14 hours long, only the parts needed for the project are used.

- **36 Connecting to Camera / 37 Using Video Files** - reading a video frame by frame
- **42 Template Matching** - finding a small image inside a bigger one
- **58 Optical Flow** - following points between frames
- **MeanShift and CamShift** - tracking an object by its colour
- **64 Tracking APIs** - OpenCV's built-in trackers

### What the Course Does

- Box drawn by hand around the object on the first frame
- Tracker follows the object through the video
- Compares Boosting, MIL, KCF, TLD and MedianFlow

### What Is Different

- **Video** - recorded slow-motion swings instead of a webcam
- **Playback** - one frame at a time to see where the tracker loses the club
- **CSRT** - added as a sixth tracker, usually the most accurate
- **OpenCV version** - the course uses an older version:
  - opencv-contrib-python needed, the normal package only has MIL
  - Boosting, TLD and MedianFlow moved to cv2.legacy
  - tracker name set manually, the course's way no longer works

### Why This Is Only a Test

- The golfer can't draw a box, so this can't be in the final app
- Used to compare trackers and build the parts that stay: reading the video, saving club positions, drawing the club path
- YOLO will find the club head automatically later, only that step changes

### Expected Result

Club head is fastest and most blurred at the bottom of the swing, even in slow motion (see Slow-Motion Test). Trackers will likely lose it there, which supports using YOLO.

### References

- [OpenCV docs](https://docs.opencv.org/5.0/)
- [OpenCV legacy trackers](https://docs.opencv.org/5.0/extra_modules/tracking_legacy.html)
- [Object tracking using OpenCV (LearnOpenCV)](https://learnopencv.com/object-tracking-using-opencv-cpp-python/)
- [Udemy course](https://www.udemy.com/course/python-for-computer-vision-with-opencv-and-deep-learning/learn/lecture/12505470#content)

### Results - 12 November 2026

Tested all six trackers on IMG_9116.mov, club head selected by hand on the first frame.

- **All trackers** - lost the club head during the takeaway or backswing
- **Best result** - lost it at the start of the takeaway, with the club still near the hands
- **MedianFlow** - box stayed where it started when the club head moved
- **CSRT** - locked onto the hi-vis vest once the club passed the hands and stayed there

### Why the Trackers Fail

- Club head moves too far between frames for the tracker to follow
- Club head is small and blurred, so there's little to match
- Tracker jumps to the brightest object nearby (hi-vis vest)
- Start of the video may be normal speed, not slow motion (OpenCV reads 39.8 fps average)

### What This Means

OpenCV trackers can't follow the club head through a swing. This supports using YOLO, which finds the club head in each frame on its own instead of following it from the frame before.

### New Recordings - 12 November 2026

Recorded 4 new swings with the phone lower, closer and no hi-vis. Tested CSRT and TLD on IMG_9124.mov.

- Same result as the old videos
- Tracker follows the back of the club head, then loses it once the club head turns or reaches the body

### Why the Better Setup Didn't Help

- Club head rotates during the swing, so it doesn't look the same from frame to frame
- Club head goes behind and in front of the body
- OpenCV trackers need the object to look the same in each frame, so a better camera setup can't fix this

### Decision

Stop testing OpenCV trackers and try YOLO, which looks for the club head in every frame on its own.

### YOLO Standard Model - 12 November 2026

Ran the standard YOLO model (yolo11n) on IMG_9124.mov.

- **Person** - found me in every frame
- **Club head** - picked up as a sports ball, a kite on the backswing and a baseball bat for a split second

The standard model can see the club moving, even where the OpenCV trackers lost it, but it doesn't know what a golf club is. A model trained on golf clubs is needed.

### First Trained Model - 12 November 2026

Trained YOLO11n on the club-head-1chrz dataset (Roboflow Universe, CC BY 4.0) on Google Colab with a T4 GPU.

- **Dataset** - 2,628 training, 579 validation, 16 test images, one class (golf-club-head)
- **Settings** - 50 epochs, image size 640, started from yolo11n
- **Precision** - 0.98
- **Recall** - 0.95
- **mAP50** - 0.98 (target 0.85)
- **mAP50-95** - 0.56

These scores are on the dataset's own validation images. They need to be tested on my own swings to know how well it really works.

Dataset: [club head (Roboflow Universe)](https://universe.roboflow.com/project-00eed/club-head-1chrz/dataset/6)

### First Model on My Swings - 12 November 2026

Ran best.pt on IMG_9124.mov.

- Much better than the OpenCV trackers
- Finds the club head at address and the top of the backswing
- Loses it in the fast parts of the swing, then finds it again
- Never gets stuck on another object, because it looks for the club head in every frame

Missed frames are in the fastest, most blurred parts. Adding labelled frames from my own swings should help. Small gaps can be filled with interpolation.

### Saved Club Positions - 13 November 2026

Saved the club head position for every frame of IMG_9124.mov (conf 0.1).

- **All frames** - found in 436 of 536 (81%)
- **During the swing (frames 174 to 398)** - found in about two thirds
- **Biggest gaps** - 206 to 223 (fast part of the backswing), 344 to 367 (follow-through), 390 to 398

Short gaps of 1 to 5 frames can be filled with interpolation. The long gaps are too big, because a straight line would cut across the swing arc. Frames from these gaps should be labelled for the next model.

### First Club Path - 13 November 2026

Filled the short gaps in the saved positions and drew the club path over IMG_9124.mov.

- **Interpolation** - gaps of 5 frames or fewer filled with a straight line between the points either side
- **Longer gaps** - left empty, so no wrong lines are drawn
- **Result** - 44 frames filled, 56 still missing
- **Path** - downswing, impact, follow-through and finish drawn well, first half of the backswing missing

Greyscale and edge detection were considered to fix the gaps. Neither would help, because the model was trained on colour images and the blur removes the edges.

### Training on My Own Swings - 14 November 2026

Labelled the club head in frames from two of my swings in Roboflow and added them to the training images.

- **IMG_9120** - frames 195 to 436, 217 of 241 labelled. In the other 24 the club head couldn't be seen
- **IMG_9121** - frames 142 to 363, 199 of 222 labelled
- **IMG_9123 and IMG_9124** - not labelled, kept for testing
- **Training images** - 3,044 (2,628 from Universe and 416 of mine)
- **Settings** - same as the first model (50 epochs, image size 640, started from yolo11n)
- **Precision** - 0.98
- **Recall** - 0.95
- **mAP50** - 0.98
- **mAP50-95** - 0.55

The scores are the same as the first model because they are measured on the Universe validation images. The real test is running both models on a swing neither has seen.

### Comparing the Two Models - 14 November 2026

Ran both models on IMG_9124.mov, a swing neither model was trained on (conf 0.1).

- **First model (Universe images only)** - club head found in 436 of 536 frames (81%), 56 still missing after filling gaps
- **Second model (with my own frames)** - club head found in 519 of 536 frames (97%), 8 still missing after filling gaps

Adding frames from my own swings fixed most of the gaps, including the first half of the backswing. The club path is now drawn through the whole swing.

IMG_9124 was recorded in the same place and on the same day as the training swings, so this is an easy test. The model still needs to be tested on swings from a different day and place.

### Colouring the Backswing and Downswing - 26 November 2026

The colour changes at the club head's highest point. But the club keeps going after that, dropping behind the body, so the colour changes a little too early. It's still good enough to see whether the downswing comes over the top. Once the Kinect and phone videos are synced, the true top of the backswing can come from the Kinect.

### Measuring Over the Top - 26 November 2026

Compared each point in the first half of the downswing with the backswing point at the same height, and averaged the sideways gap as a percentage of the swing height. Positive means the downswing is above the backswing (over the top), negative means below (shallow, like most pros).

- **IMG_9120** - +21.7 (not right, see below)
- **IMG_9121** - 0.0 (downswing on the same line as the backswing)
- **IMG_9123** - +3.3
- **IMG_9124** - +2.3

On IMG_9120 the club head goes off the left side of the screen at the top of the backswing, so the path never reaches the real top. The highest point found is where it left the screen, partway up the backswing, so the backswing and downswing are split in the wrong place and the number isn't right. This is the same problem as the 24 frames that couldn't be labelled on this swing. Filming with more space to the left of the golfer would help, and the Kinect can give the top of the backswing from the hands, so this should be fixed once the videos are synced.

IMG_9120 and IMG_9121 were used to train the model, so IMG_9123 and IMG_9124 are the fairer tests.

### Cut-off Points for Over the Top - 27 November 2026

No published cut-off points were found in the same units as my measurement. Launch monitors like TrackMan measure club path at impact in degrees, from above. A negative club path means out-to-in, which is linked to a slice. My measurement is the shape of the downswing compared with the backswing, from behind, so the two can't be converted.

The sources do agree on the direction:

- Pros shallow the club, so their downswing comes down below the backswing
- Most amateurs come over the top with an out-to-in path
- The path alone can't say if a shot will slice. The clubface has a bigger effect on where the ball starts

Starting cut-off points, based on my own swings:

- **Below -5%** - shallow
- **-5% to +5%** - neutral
- **Above +5%** - over the top

My three normal swings measured between 0 and +3.3, so the measurement wobbles by about 3%. The ±5 margin stops that being called a fault. These need checking on more swings and more golfers, ideally against a launch monitor.

### References for Over the Top

- [Trackman: 6 numbers all amateur golfers should know](https://trackman.com/blog/golf/six-trackman-numbers-every-amateur-golfer-should-know)
- [GolfWRX: Analyzing golfers' favorite shots on Trackman](https://golfwrx.com/237117/analyzing-golfers-favorite-shots-on-trackman/)
- [GolfWRX: By the numbers, how to hit a draw](https://golfwrx.com/228417/by-the-numbers-how-to-hit-a-draw/)
- [Titleist: Physics of ball striking](https://www.titleist.com/learning-lab/performance/physics-of-ball-striking-in-golf)

### Checking the Results - 28 November 2026

Checked each swing on the results page by comparing the result under the video with the coloured club path.

- **IMG_9121** - Neutral (0.0%). The green downswing comes down on the blue backswing.
- **IMG_9123** - Neutral (3.3% above). The green comes down close to the blue.
- **IMG_9124** - Neutral (2.3% above). The green comes down close to the blue.
- **IMG_9120** - Over the top (21.7% above), but this is wrong because the club goes off the left of the screen at the top.

When the top of the backswing is in shot, the result matches what can be seen on the video. None of my swings came over the top, so the over the top result hasn't been seen on a real swing yet. A swing that does come over the top is needed to check that part.

### Left-Handed Swing - 1 December 2026

Swung left-handed with my right-handed clubs, so the swing is mirrored and the club head is upside down.

- **Club path** - followed the club correctly, even though the model was never trained on a swing like this
- **Colours** - stayed blue for almost the whole swing
- **Result** - (what it showed under the video), but this can't be trusted

On this swing the club head went higher at the finish than at the top of the backswing. The code takes the highest point as the top of the backswing, so it split the swing at the finish. Using the highest point only works when the top of the backswing is the highest the club goes. Getting the top of the backswing from the Kinect, or only looking for it before the club comes back down past the ball, would fix this.

### Driver Swing - 1 December 2026

- **Club path** - mostly followed the club
- **Spike** - the path jumped for a moment as the club crossed my body
- **Result** - (what it showed under the video)

A driver head is much longer from front to back than an iron head. As the club turns, the model seems to jump from boxing the face to boxing the back of the head, so the centre of the box moves and makes a spike. The model was trained on iron heads, so it hasn't learned where a driver head starts and ends.

Possible fixes:

- Label driver frames with a box around the whole head and add them to the training
- Ignore points that jump too far from the points either side, since the club head can't move that far in one frame

### Fixing the Start of the Downswing - 1 December 2026

The downswing used to start at the club head's highest point. After that point the club keeps going, dropping behind my head before it comes down, so that part was being measured as downswing. It sat on the inside of the backswing and cancelled out the real downswing.

Now the code finds impact first (the first time the club comes back down to the ball), then looks for the top only before impact, then walks back from impact to find where the club starts coming down. Only the real downswing is compared with the backswing. This also fixes the left-handed swing, where the finish was higher than the top.

The colours now come from the same split: blue for the backswing, green for the downswing and orange for the follow-through. The follow-through was also green before, which made it look like the downswing came in on the inside when it was really the follow-through.

New results:

- **IMG_9120** - Neutral (3.8%)
- **IMG_9121** - Over the top (9.3%)
- **IMG_9123** - Over the top (8.2%)
- **IMG_9124** - Neutral (3.4%)
- **IMG_9146** - Over the top (7.0%)
- **IMG_9148** - Over the top (21.1%)

The green now starts a little late, because the body and hands start the downswing before the club head turns down. The Kinect can find the start of the downswing from the hands.

The ±5% cut-off points were set using the old numbers, which were wrong. With the fix my swings measure between 3.4% and 9.3%, so the cut-off points need checking again on more swings.
