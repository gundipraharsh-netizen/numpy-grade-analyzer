import numpy as np
from data import student_names, marks

# --- Basic Statistics ---
def get_statistics():
    stats = {
        "mean"   : np.mean(marks),
        "median" : np.median(marks),
        "std"    : np.std(marks),
        "highest": np.max(marks),
        "lowest" : np.min(marks)
    }
    return stats

# --- Grade Assignment ---
def get_grades():
    grades = np.where(marks >= 90, "A",
             np.where(marks >= 75, "B",
             np.where(marks >= 60, "C",
             np.where(marks >= 45, "D", "F"))))
    return grades

# --- Pass or Fail ---
def get_pass_fail():
    result = np.where(marks >= 50, "Pass", "Fail")
    return result

# --- Rankings ---
def get_rankings():
    ranked_indices = np.argsort(marks)[::-1]
    ranked_names = [student_names[i] for i in ranked_indices]
    ranked_marks = marks[ranked_indices]
    return ranked_names, ranked_marks

# --- Histogram Data ---
def get_histogram():
    counts, bin_edges = np.histogram(marks, bins=[0,40,50,60,75,90,100])
    return counts, bin_edges