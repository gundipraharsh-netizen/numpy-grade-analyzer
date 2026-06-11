from analyzer import get_statistics, get_grades, get_pass_fail, get_rankings, get_histogram
from data import student_names, marks

def print_report():

    print("=" * 50)
    print("       STUDENT GRADE ANALYZER REPORT")
    print("=" * 50)

    # --- Statistics ---
    stats = get_statistics()
    print("\n📊 CLASS STATISTICS")
    print(f"  Average Mark : {stats['mean']:.2f}")
    print(f"  Median Mark  : {stats['median']:.2f}")
    print(f"  Std Deviation: {stats['std']:.2f}")
    print(f"  Highest Mark : {stats['highest']}")
    print(f"  Lowest Mark  : {stats['lowest']}")

    # --- Individual Results ---
    grades    = get_grades()
    pass_fail = get_pass_fail()
    print("\n📋 INDIVIDUAL RESULTS")
    print(f"  {'Name':<12} {'Marks':<8} {'Grade':<8} {'Result'}")
    print("  " + "-" * 38)
    for i in range(len(student_names)):
        print(f"  {student_names[i]:<12} {marks[i]:<8} {grades[i]:<8} {pass_fail[i]}")

    # --- Rankings ---
    ranked_names, ranked_marks = get_rankings()
    print("\n🏆 RANKINGS (High to Low)")
    for rank, (name, mark) in enumerate(zip(ranked_names, ranked_marks), start=1):
        print(f"  {rank}. {name:<12} {mark}")

    # --- Histogram ---
    counts, bin_edges = get_histogram()
    labels = ["0-40 ", "40-50", "50-60", "60-75", "75-90", "90-100"]
    print("\n📈 MARKS DISTRIBUTION")
    for label, count in zip(labels, counts):
        bar = "█" * count
        print(f"  {label} | {bar} {count}")

    print("\n" + "=" * 50)