import os
import cv2


class FrameExtractor:

    def __init__(self, output_folder="frames"):
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def extract_frames(self, video_path, interval=30):
        """
        Extract frames from a video.

        Parameters
        ----------
        video_path : str
            Path to video.

        interval : int
            Save one frame every 'interval' frames.

        Returns
        -------
        list
            List of extracted frame paths.
        """

        frame_paths = []

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            raise Exception(f"Unable to open video: {video_path}")

        frame_count = 0
        saved_count = 0

        while True:

            success, frame = cap.read()

            if not success:
                break

            if frame_count % interval == 0:

                frame_name = f"frame_{saved_count:04d}.jpg"

                frame_path = os.path.join(
                    self.output_folder,
                    frame_name
                )

                cv2.imwrite(frame_path, frame)

                frame_paths.append(frame_path)

                saved_count += 1

            frame_count += 1

        cap.release()

        return frame_paths