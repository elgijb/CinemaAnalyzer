import random
import sys

NAMES = ["Noa", "Dan", "Maya", "Omer", "Roni", "Eli", "Hadar", "Alon", "Shira", "Itay"]

def create_cinema_hall(rows=5, cols=4, fill_prob=0.65, seed=None):
    if seed is not None:
        random.seed(seed)
    hall = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            if random.random() < fill_prob:
                name = random.choice(NAMES)
                age = random.randint(8, 80)
                row.append((name, age))
            else:
                row.append(None)
        hall.append(row)
    return hall

def print_hall(hall):
    print("\nCinema Hall:")
    for r, row in enumerate(hall, 1):
        cells = []
        for c, cell in enumerate(row, 1):
            if cell is None:
                cells.append("[Empty]")
            else:
                cells.append(f"[{cell[0]}:{cell[1]}]")
        print(f"Row {r:>2}: " + " ".join(cells))
    print()

def children_under_18_per_row(hall):
    counts = []
    for row in hall:
        cnt = sum(1 for cell in row if isinstance(cell, tuple) and cell[1] < 18)
        counts.append(cnt)
    return counts

def row_with_highest_average_age(hall):
    best_idx = None
    best_avg = -1
    for i, row in enumerate(hall):
        ages = [cell[1] for cell in row if isinstance(cell, tuple)]
        if ages:
            avg = sum(ages) / len(ages)
            if avg > best_avg:
                best_avg = avg
                best_idx = i
    return best_idx, best_avg

def find_name_locations(hall, name):
    locations = []
    for r, row in enumerate(hall):
        for c, cell in enumerate(row):
            if isinstance(cell, tuple) and cell[0] == name:
                locations.append((r, c, cell[1]))
    return locations

def age_group_label(age):
    if age <= 12:
        return "Kids (≤12)"
    if 13 <= age <= 17:
        return "Teens (13–17)"
    if 18 <= age <= 64:
        return "Adults (18–64)"
    return "Seniors (65+)"

def age_group_counts(hall):
    groups = {"Kids (≤12)": 0, "Teens (13–17)": 0, "Adults (18–64)": 0, "Seniors (65+)": 0}
    for row in hall:
        for cell in row:
            if isinstance(cell, tuple):
                groups[age_group_label(cell[1])] += 1
    return groups

def sort_groups_desc(groups_dict):
    return sorted(groups_dict.items(), key=lambda kv: kv[1], reverse=True)

def load_second_hall_or_generate(rows=10, cols=10, seed=None):
    try:
        import cinema_hall2
        if hasattr(cinema_hall2, "CINEMA_HALL_2"):
            return cinema_hall2.CINEMA_HALL_2
        if hasattr(cinema_hall2, "get_hall"):
            return cinema_hall2.get_hall()
    except Exception:
        pass
    return create_cinema_hall(rows, cols, fill_prob=0.65, seed=seed)

def unique_names_in_each(h1, h2):
    def names_set(h):
        s = set()
        for row in h:
            for cell in row:
                if isinstance(cell, tuple):
                    s.add(cell[0])
        return s
    s1 = names_set(h1)
    s2 = names_set(h2)
    only1 = sorted(list(s1 - s2))
    only2 = sorted(list(s2 - s1))
    return only1, only2

def exact_matches_both_halls(h1, h2):
    def multiset_name_age(h):
        d = {}
        for row in h:
            for cell in row:
                if isinstance(cell, tuple):
                    key = (cell[0], cell[1])
                    d[key] = d.get(key, 0) + 1
        return d
    m1 = multiset_name_age(h1)
    m2 = multiset_name_age(h2)
    inter = []
    for key in m1:
        if key in m2:
            inter.extend([key] * min(m1[key], m2[key]))
    return inter

def analyze_single_hall(hall):
    print_hall(hall)
    counts = children_under_18_per_row(hall)
    print("Children under 18 per row:")
    for i, cnt in enumerate(counts, 1):
        print(f"Row {i}: {cnt}")
    idx, avg = row_with_highest_average_age(hall)
    if idx is not None:
        print(f"\nRow with highest average age: Row {idx+1} (avg {avg:.2f})")
    else:
        print("\nRow with highest average age: None (no viewers)")
    name = input("\nEnter a name to search (e.g., Noa): ").strip()
    locs = find_name_locations(hall, name)
    if not locs:
        print(f"No viewer named '{name}' found.")
    else:
        print(f"Viewer(s) named '{name}' found at:")
        for r, c, age in locs:
            print(f"- Row {r+1}, Seat {c+1}, Age {age}")
    groups = age_group_counts(hall)
    ordered = sort_groups_desc(groups)
    print("\nAge groups (descending by count):")
    for label, cnt in ordered:
        print(f"- {label}: {cnt}")
    print()

def compare_two_halls(h1, h2):
    print("\nComparing two cinema halls...")
    only1, only2 = unique_names_in_each(h1, h2)
    print("\nNames only in Hall 1:")
    if only1:
        for n in only1:
            print(f"- {n}")
    else:
        print("- None")
    print("\nNames only in Hall 2:")
    if only2:
        for n in only2:
            print(f"- {n}")
    else:
        print("- None")
    both = exact_matches_both_halls(h1, h2)
    print("\nExact matches in both halls (same name and age):")
    if both:
        for name, age in both:
            print(f"- {name}, Age {age}")
    else:
        print("- None")
    print()

def main():
    print("Cinema Analyzer")
    try:
        rows = int(input("Enter number of rows for Hall 1 (default 5): ") or "5")
        cols = int(input("Enter number of columns for Hall 1 (default 4): ") or "4")
    except ValueError:
        rows, cols = 5, 4
    hall1 = create_cinema_hall(rows, cols, fill_prob=0.65)
    print("\nHall 1 created.")
    analyze_single_hall(hall1)
    use_second = input("Compare with a second hall? (yes/no): ").strip().lower()
    if use_second == "yes":
        hall2 = load_second_hall_or_generate(rows=10, cols=10)
        print("\nHall 2 is ready.")
        compare_two_halls(hall1, hall2)
    print("Done.")

if __name__ == "__main__":
    main()
