import numpy as np
import keyboard
import time
import msvcrt
import os

def video_to_ops(frames):
    op_frames = []
    for frame in frames:
        op_frame = []
        for y,row in enumerate(frame):
            for x,pixel in enumerate(row):
                if pixel == 1:
                    op_frame.append({"rows":[y],"cols":[x]})
            op_frames.append(op_frame)

    return op_frames


def test_video_to_ops(frames):
    def frame_to_ops(frame):
        frame_array = np.asarray(frame, dtype=np.uint8)
        rows, cols = frame_array.shape
        uncovered = (frame_array == 1)
        ops = []

        def biclique_from_row(row_idx):
            candidate_cols = set(np.nonzero(uncovered[row_idx, :])[0].tolist())
            if not candidate_cols:
                return set(), set()
            candidate_rows = {row for row in range(rows) if all(uncovered[row, col_idx] for col_idx in candidate_cols)}
            return candidate_rows, candidate_cols

        def biclique_from_col(col_idx):
            candidate_rows = set(np.nonzero(uncovered[:, col_idx])[0].tolist())
            if not candidate_rows:
                return set(), set()
            candidate_cols = {col for col in range(cols) if all(uncovered[row, col] for row in candidate_rows)}
            return candidate_rows, candidate_cols

        while uncovered.any():
            best_rows, best_cols = None, None
            best_area = 0

            for row_idx in range(rows):
                if not uncovered[row_idx].any():
                    continue
                candidate_rows, candidate_cols = biclique_from_row(row_idx)
                area = len(candidate_rows) * len(candidate_cols)
                if area > best_area:
                    best_area = area
                    best_rows, best_cols = candidate_rows, candidate_cols


            for col_idx in range(cols):
                if not uncovered[:, col_idx].any():
                    continue
                candidate_rows, candidate_cols = biclique_from_col(col_idx)
                area = len(candidate_rows) * len(candidate_cols)
                if area > best_area:
                    best_area = area
                    best_rows, best_cols = candidate_rows, candidate_cols


            if best_area == 0:
                row_idx, col_idx = np.argwhere(uncovered)[0]
                best_rows, best_cols = {int(row_idx)}, {int(col_idx)}


            rows_list = sorted(best_rows)
            cols_list = sorted(best_cols)
            ops.append({'rows': rows_list, 'cols': cols_list})
            for row in best_rows:
                for col in best_cols:
                    uncovered[row, col] = False

        return ops


    return [frame_to_ops(frame) for frame in frames]

