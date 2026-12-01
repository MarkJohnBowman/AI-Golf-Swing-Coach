# Development Log

A record of the work done on the project each session, the reasons behind decisions, and what is planned next.

## Background – How the Project Got to This Point

Before any setup work started, the project idea went through a few stages:

- **Original idea** – an AI golf coach that could tell golfers what was wrong with their swing and point them to the right drill, instead of guessing from videos online. This came from my own experience as a golfer.
- **First supervisor meeting (15 Oct 2026)** – Damien Costello liked the idea and showed examples of similar projects. He suggested looking into **YOLO** for detection and the **Kinect v2** because it has built-in skeleton tracking. A two-camera setup was also discussed.
- **Research** – papers and existing apps were reviewed in the research notebook. The most useful was *Twelfth Tee* (Zhai & Park, 2025), which used GPT-4 to give swing feedback. It worked well, but golfers found it hard to know which fault to fix first, it had no club tracking, and the AI picked drills from general knowledge. This shaped three key decisions:
  - show **one main fault at a time**
  - track the **club** as well as the body
  - give the AI a **drill library** to choose from (RAG) so it does not make up advice
- **Two-camera decision** – research showed the Kinect only records at 30 frames per second, which is too slow to track a fast-moving club. The design became: **Kinect from the front** for the body, and a **phone from behind at 240fps** for the club.
- **Web app instead of a phone app** – with the laptop and Kinect in front of the golfer and the phone behind them, the golfer would not be able to see a phone screen. So the results are shown on the laptop, and the phone is only used as a camera.
- **Proposal feedback (27–28 Oct 2026)** – Damien asked for all writing to be in the third person, for the context to focus on golf improvement and getting the right drills, and for the proposal to describe what the project *proposes* rather than what it *will* do. The proposal was updated and submitted.

## 3 November 2026 - Setting Up the Repository and CI

### What Was Done

- Created the GitHub repository and wrote the README.
- Cloned it onto the laptop and set up VS Code as the main tool.
- Created a folder for each part of the system, based on the design from the research:
  - `backend/` – analysis and AI coaching (Python, FastAPI)
  - `web/` – the web app on the laptop (React)
  - `capture/kinect/` – the Kinect app (C#)
  - `capture/phone/` – the phone camera app (React Native)
  - `ml/` – training the YOLO club detection model
  - `drills/` – the drill library for the AI coach
  - `deploy/` – Docker setup
  - `docs/` – plan, meetings, research and design decisions
- Added a `.gitignore` so things like API keys, videos and large model files are not uploaded.
- Wrote the project plan with the milestones from the proposal.
- Set up a CI pipeline using GitHub Actions. Claude (an AI assistant) was used to help write the pipeline file and explain how each part works.

### How the CI Pipeline Works

- It runs every time code is pushed to GitHub.
- It checks that all the documentation is formatted properly.
- It has a separate check for each part of the project (backend, web app, phone app, Kinect app). These only switch on once that folder has code in it, so the pipeline passes now and grows as the project is built.
- A final **CI status** check only passes if everything else passed.

### Problems and How They Were Fixed

- **Push was rejected** – the README had been edited on the GitHub website, so GitHub had a change the laptop did not. Fixed by running `git pull` first. Lesson: make all changes in VS Code.
- **First pipeline run failed** – the docs check found that `project-plan.md` was missing a blank line at the end. Fixed it and turned on the VS Code setting that adds one automatically. Good to see the pipeline catching mistakes straight away.

### Next Steps

- Turn on branch protection so all changes go through pull requests.
- Write the requirements document.
- Write the architecture document.
- Add notes from the supervisor meetings and a summary of the research.
- Set up the CD pipeline for releases.
- Create labels, milestones, issues and a Project board on GitHub.

## 4 - 5 November 2026 - Planning, Docs and Weekly Epics

### What Was Done

- Met Damien and showed the repository, CI pipeline, epics and project board.
- Turned on branch protection
- Added the meeting notes, research summary, requirements and architecture documents.
- Closed Epic 1.
- Changed M1 to Kinect capture
- Removed dates from the milestones in project
plan as they change often.
- Moved the CD pipeline to later in the project as it is not needed yet.
- Started Epic 2: Camera Capture (Kinect)

### Problems and How They Were Fixed

- **Missing comma** in the markdownlint settings file broke the docs check. Fixed by correcting the file.
- **Bold line used as a heading** in the research summary failed the docs check. Fixed by changing it to plain text.
- **GitHub Actions outage** on 4 Nov delayed the checks. The pull requests were left open until the checks passed, instead of bypassing them.

### Next Steps

- Epic 2: Phone capture this week.

## 5 November 2026

### What I did

- Tried to connect the Kinect. It was plugged into the HDMI port, but it needs the Kinect Adapter for Windows to work on a PC. I didn't have one, so I started the phone epic (Epic 3) first. Damien said either camera was fine for this week.
- 3.1 - Recorded test swings on my phone in normal and slow motion. The club is blurry in both, but less blurry in slow motion. I added screenshots to the research doc.
- 3.2 - Set up the backend with FastAPI. Added a health check and a test. The backend job in CI ran for the first time.

### Problems

- The push failed because GitHub was down. I waited and pushed again later.

## 7 November 2026

### What I did

- Added the Python build and test files to .gitignore so they don't get committed.
- 3.3 - Made an upload page for the phone. The phone opens the page in its browser and sends the video to the laptop, which saves it in an uploads folder. Only .mp4 and .mov files are allowed.
- Wrote tests for the upload. They use a temporary folder so they don't touch the real uploads folder.
- Uploaded a real slow-motion swing from my phone and it worked.

### Problems

- VS Code tried to open the video as text. Videos have to be opened in a media player.

## 9 November 2026

### What I did

- 3.4 - Added a page on the laptop that lists the uploaded videos and plays the one I click.
- Numbered all the GitHub issues (1.1, 2.1, 3.1 and so on).

### Problems

- The video list was empty when I tested it. The server was saving videos to a different folder depending on where I started it from. I fixed it so it always uses backend/uploads. The tests didn't catch this because they use a temporary folder, so testing it by hand was important.
- Ruff failed because my imports weren't in order. ruff check --fix sorted them.

## 10 November 2026

### What I did

- 3.5 - Recorded 5 slow-motion swings from behind at home, uploaded them from my phone and played them back on the laptop.
- 3.6 - Changed the page to look like the results screen I planned. It has the swing list on the left and two panels. One is for the Kinect skeleton later and the other plays the phone video.
- Thought about how recording could start on its own later. I'll get it working with saved videos first.

### Next

- Meeting with Damien on 11 November to show the phone capture and the results page.
- Then Epic 2 (Kinect).

## 11 November 2026

### What I did

- Met Damien and showed the phone capture and the results page with my uploaded swings.
- Still waiting on the Kinect adapter, so we agreed I'd work on club tracking with OpenCV this week.
- Damien told me about a Udemy course on OpenCV to look into.

## 12 November 2026

### What I did

- Made Epic 5 (Club Tracking with OpenCV).
- Bought a Udemy OpenCV course to use as my main reference. I'm only doing the lessons I need and keeping my code as close to the course as I can.
- Added notes to the research doc comparing what I'm doing with the course.
- 5.1 - Read a swing video frame by frame with OpenCV. OpenCV says the video is 39.8 fps with 550 frames, even though the phone records slow motion at 240fps. I think it's giving an average because the video has normal-speed and slow-motion parts.
- 5.2 - Tested all six OpenCV trackers on the club head. I drew a box around the club head on the first frame and the tracker follows it. Every tracker lost the club during the takeaway or backswing. CSRT jumped to my hi-vis vest and stayed there. I got the same result on a second swing.
- 5.7 - Recorded 4 new swings with the phone lower, closer and no hi-vis. The trackers still lost the club once it turned or reached my body. A better camera setup can't fix that, because the trackers need the club head to look the same in every frame.
- Changed Epic 5 to use YOLO instead of the OpenCV trackers.
- Ran the standard YOLO model on a swing. It found me as a person, but guessed the club was a sports ball, a kite or a baseball bat, because it doesn't know what a golf club is.
- Looked at a ready-made club head model on Roboflow, but it runs in the cloud, so my frames would leave the laptop. Decided to train my own model instead.
- Trained YOLO11n on Google Colab using a club head dataset from Roboflow Universe (about 3,200 images). It scored 0.98 mAP50 on the dataset's own validation images.
- Ran my model on my swings. Much better than the trackers. It loses the club in the fastest parts of the swing but finds it again. Lowering the confidence to 0.1 helped.

### Problems

- The course uses an older version of OpenCV. I had to install opencv-contrib-python, and some trackers have moved to cv2.legacy.
- The video was too big for my screen, so I shrank each frame with cv2.resize.
- Closing the video window with the X didn't stop the script. Now I press q or ESC to quit.
- Pressing space for every frame was too slow, so I changed waitKey(0) to waitKey(30) so it plays by itself.
- Ruff wanted a blank line between import sys and import cv2.
- Markdownlint failed on bare links and two blank lines in a row in the research doc.
- The camera was too high in my first videos. Most of the frame is sky and the club head is tiny.
- Installing Ultralytics also installed opencv-python, which clashes with opencv-contrib-python. I uninstalled it and reinstalled contrib.
- Roboflow gave me an API key in its example code. I kept it out of my code and GitHub, because anyone with it could use my account.

## 13 November 2026

### What I did

- 5.3 - Saved the club head position for every frame of a swing to a CSV file. YOLO found it in 436 of 536 frames (81%), but only about two thirds during the actual swing.
- Found the biggest gaps: the fast part of the backswing (18 frames), the follow-through and coming into the finish.
- Looked into whether greyscale or edge detection would help. Decided they wouldn't, because the model was trained on colour images and the blur removes the edges anyway.
- 5.4 - Filled gaps of 5 frames or fewer with interpolation, which is a straight line between the points either side. Longer gaps are left empty so no wrong lines get drawn. 44 frames were filled and 56 were still missing.
- Drew the club path over the video and saved it as a new video. The downswing, impact and follow-through were drawn well, but the first half of the backswing was missing.
- Closed Epic 5 and planned Epic 6 to train the model on my own swings.

### Problems

- The filled positions file showed up in Git. Changed .gitignore to ignore all the club positions files.

## 14 November 2026

### What I did

- Made Epic 6 (Train the Club Head Model on My Own Swings).
- 6.1 - Saved every frame from three of my new swings as pictures, then deleted the frames where the club wasn't moving.
- 6.2 - Labelled the club head in Roboflow for two swings (IMG_9120 and IMG_9121), 416 frames. Kept IMG_9123 and IMG_9124 for testing.
- 6.3 and 6.4 - Added my frames to the Universe training images and trained YOLO11n again on Colab with the same settings. The scores were the same as the first model, because they are measured on the Universe images.
- 6.5 - Ran the new model on IMG_9124, which neither model had seen. It found the club head in 519 of 536 frames (97%), up from 436 (81%). After filling gaps only 8 frames are missing, down from 56. The club path now covers the whole swing, including the backswing.

### Problems

- Roboflow showed the frames in upload order, not swing order, which made labelling slower.
- Clicking Add to Dataset in the labelling screen only added the one frame I had open. I had to add the rest from the Annotated tab.
- The two swings ended up with two different class names in Roboflow. Fixed it in Colab by setting every label to class 0.
- In 24 frames of the first swing the club head couldn't be seen at all, so they weren't labelled.

### Next

- Test the model on swings from a different day and place.
- Show Damien the club path at the next meeting.

## 20 November 2026

### What I did

- Still waiting on the Kinect adapter.
- Added Epic 7 to the changes in the project plan.
- 7.1 - Moved the gap filling from my fill_gaps.py script into the backend as a function, and wrote tests for it. They check a short gap gets filled, a long gap and a gap at the start are left empty, and the original list isn't changed.
- 7.1 - Added find_club_path to the backend. It's my save_positions.py script as a function. It runs the model on every frame, fills the short gaps and saves the time of each frame.
- Tested it by hand on IMG_9124. The frames weren't evenly spaced in time (0.0, 0.012, 0.028 seconds), which shows why the time of each frame needs to be saved.

### Problems

- Put the YOLO and OpenCV imports inside the function, because CI doesn't install YOLO and the tests would fail if they were at the top of the file.

### Next

- 7.2 - Find the club path automatically after a swing is uploaded, and add an endpoint to get it.

## 22 November 2026

### What I did

- 7.2 - After a swing is uploaded, the backend now finds the club path in the background and saves it next to the video as a JSON file. The phone gets its response straight away and doesn't have to wait.
- Added an endpoint, /api/videos/{filename}/path, so the results page can get the club path for a swing.
- If the model file isn't there, like in CI, it skips finding the path, so the upload tests still pass.
- Wrote tests for the new endpoint and for uploading without the model.
- Tested it by finding the path for IMG_9124 and opening the endpoint in the browser. It showed the list of points with the time, x and y of each.

### Next

- 7.3 - Draw the club path over the video on the results page.

## 23 November 2026

### What I did

- 7.3 - The results page now draws the club path over the down-the-line video. The line grows with the club as the video plays, and goes back if I pause and drag the video back.
- Put a canvas on top of the video to draw on. The path is in the video's real pixels, so it gets scaled down to the size the video is shown at.
- Only the points up to the video's current time are drawn, using the time saved for each frame in 7.1. This keeps the line in time with the club even though the frame rate isn't fixed.
- Shows "Club path not ready yet" for swings that don't have a path.
- Tested it on IMG_9124 and the line follows the club through the whole swing.

### Problems

- The canvas wasn't lined up at first because it was outside the box with the video, and the old CSS stretched the video box wider than the video. Put them in the same box and removed the old width.

### Next

- 7.4 - Find the paths for my other swings, test the whole thing from the phone, and add how to run it to the README.

## 24 November 2026

### What I did

- 7.4 - Made a script that finds the club path for every swing that was already uploaded, using the same function as the upload.
- It took about 2 minutes per swing on my laptop, because YOLO runs on the processor and checks about 500 frames per swing.
- Moved the swings filmed with the old camera setup out of the app, because the club path doesn't work well on them. Kept them for the research results.
- Tested the whole thing from the phone. Uploaded a swing, and a couple of minutes later the club path showed on the laptop without me running anything.

### Next

- Epic 8 - Find the swing phases (address, top and impact) and the tempo from the club path.
- Start the drill library for the AI coach on days I'm not coding.
- Kinect capture (Epic 2) when the adapter arrives.
- Finding the club path could be made faster later, for example by only checking the frames during the swing.

## 25 November 2026

### What I did

- Met Damien and showed the club tracking, the trained YOLO model and the club path in the web app.
- He asked what information I could get from the club path, and I said whether the swing comes over the top.
- He asked me to test a left-handed swing and a driver.
- Planned Epic 8 around measuring over the top, starting with colouring the backswing and downswing differently.
- The Kinect adapter was waiting when I got home.

## 26 November 2026

### What I did

- Changed Epic 8 to over the top detection instead of swing phases and tempo, after talking to Damien.
- 8.1 - Coloured the backswing blue and the downswing green on the results page. The colour changed at the club head's highest point.
- Noticed the colour changed too early, because the club keeps going behind my body after its highest point. Left it for now, since the Kinect should give the real top.
- 8.2 - Measured how far the downswing comes down above or below the backswing. Each downswing point is compared with the backswing point at the same height, and the average sideways gap is turned into a percentage of the swing height, so camera distance doesn't matter.
- It works out which side the ball is on, so left-handed swings are mirrored automatically.

### Problems

- On IMG_9120 the club went off the left of the screen at the top, so the top wasn't found and the number was wrong.

## 27 November 2026

### What I did

- 8.3 - Looked for published cut-off points for over the top. Couldn't find any in the same units, because launch monitors like TrackMan measure club path at impact in degrees. Set my own starting cut-off points from my swings: below -5% shallow, -5% to +5% neutral, above +5% over the top.
- 8.4 - Each swing is now sorted into shallow, neutral or over the top, and the result is shown under the video.
- Learned the measurement can be given to the LLM as a fault and how bad it is, but it can't say for certain the ball will slice, because that also depends on the clubface.

### Problems

- Typo in an import (swing_reult) made Ruff fail.
- Two headings called References in the research doc failed the docs check.

## 28 November 2026

### What I did

- 8.5 - Checked the results on my swings against the coloured club path.

## 1 December 2026

### What I did

- 8.6 and 8.7 - Recorded a left-handed swing with my right-handed clubs and a driver swing, as Damien asked.
- The left-handed path followed the club, but the finish was higher than the top of the backswing, so the swing was split in the wrong place.
- The driver mostly worked, but the path spiked as the club turned, because the model jumps between the face and the back of the driver head. The model was only trained on irons.
- Noticed the numbers didn't match what I could see, so looked at the data point by point.
- Found the downswing was being started at the highest point, which included the club dropping behind my head. That part sat on the inside and cancelled out the real downswing.
- Fixed it by finding impact first, finding the top only before impact, and then walking back from impact to find where the downswing starts. This also fixed the left-handed high finish.
- Coloured the follow-through orange. Before, it was green like the downswing, which made it look like the downswing came in on the inside.
- Made a script that prints the time of the top, the start of the downswing and impact for each swing, so I can check them on the video.
- With the fix, my swings measure between 3.4% and 9.3%, and some now come out as over the top.

### Problems

- The green now starts a little late, because the body and hands start the downswing before the club head turns down.

### Next

- Show Damien the results tomorrow.
- Check the cut-off points again with the new numbers.
- Epic 2 (Kinect), which should give the real top of the backswing and start of the downswing from the hands.
