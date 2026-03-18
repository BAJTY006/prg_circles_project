import math

def radius_sum(circle_1, circle_2):
    r_total = circle_1["r"] + circle_2["r"]
    return r_total

def euclid_distance(circle_1, circle_2):
    d = ((circle_2["x"] - circle_1["x"]) ** 2) + ((circle_2["y"] - circle_1["y"]) ** 2)
    return math.sqrt(d)

def has_intersection(circle_1, circle_2):
    d = euclid_distance(circle_1, circle_2)
    r = radius_sum(circle_1, circle_2)
    result = {}
    if d > r:
        result["intersects"] = False
        result["intersections_count"] = 0
    elif d < r:
        result["intersects"] = True
        result["intersections_count"] = 2
    else:
        result["intersects"] = True
        result["intersections_count"] = 1
    return result


if __name__ == "__main__":
    circle_1 = {"x": 0, "y": 0, "r": 2}
    circle_2 = {"x": 3, "y": 0, "r": 1}
radius_sum = radius_sum(circle_1, circle_2)
print(radius_sum)
euclid = euclid_distance(circle_1, circle_2)
print(euclid)
intersection = has_intersection(circle_1, circle_2)
print(intersection)