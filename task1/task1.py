import random
import matplotlib.pyplot as plt # pip install matplotlib


def calculate_deepest_lake(int_list):
    left = 0
    right = len(int_list) - 1
    left_max, right_max = 0, 0
    deepest_lake = 0
    
    # for visualization
    ind = 0
    level = 0

    while left < right:
        if int_list[left] > int_list[right]:
            if int_list[right] >= right_max:
                right_max = int_list[right]
            else:
                depth = right_max - int_list[right]
                if depth > deepest_lake:
                    ind = right
                    level = right_max
                deepest_lake = max(deepest_lake, depth)
            right -= 1
        else:
            if int_list[left] >= left_max:
                left_max = int_list[left]
            else:
                depth = left_max - int_list[left]
                if depth > deepest_lake:
                    ind = left
                    level = left_max
                deepest_lake = max(deepest_lake, depth)
            left += 1

    return deepest_lake, ind, level

def find_lake_bounds(int_list, center_ind, wlevel):
    """This function finds the boundaries of the lake around the center center_ind with the water level wlevel."""

    # left to the first wall >= water level
    i = center_ind
    while i >= 0 and int_list[i] < wlevel:
        i -= 1
    left_wall = i

    # right to the first wall >= water level
    j = center_ind
    while j < len(int_list) and int_list[j] < wlevel:
        j += 1
    right_wall = j

    return left_wall, right_wall

def visualize_deepest_lake(int_list):
    depth, ind, wlevel = calculate_deepest_lake(int_list)

    xs = list(range(len(int_list)))
    plt.figure(figsize=(8, 4))
    plt.plot(xs, int_list, color="steelblue")

    left, right = find_lake_bounds(int_list, ind, wlevel)

    # hightlight lake area
    seg_x = list(range(left, right + 1))
    seg_y = int_list[left : right + 1]
    plt.plot(seg_x, seg_y, color="firebrick", linewidth=2)

    # water level (dashed lines)
    plt.hlines(y=wlevel, xmin = 0, xmax = len(int_list), colors="green", linestyles="dashed")
    plt.hlines(y=min(seg_y), xmin = 0, xmax = len(int_list), colors="green", linestyles="dashed")

    plt.title(f"Deepest lake depth: {depth}")

    plt.tight_layout()
    plt.show()

def main():
    int_list = []
    length = 26

    for _ in range(length):
        int_list.append(random.randint(0,26))

    print(f"Generated list: {int_list}")
    print(f"Depth of deepest lake: {calculate_deepest_lake(int_list)[0]}")
    visualize_deepest_lake(int_list)


if __name__ == "__main__":
    main()