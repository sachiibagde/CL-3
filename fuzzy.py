# Define fuzzy sets as dictionaries: element -> membership value (0 to 1)

A = {'x1': 0.2, 'x2': 0.7, 'x3': 1.0}
B = {'x1': 0.5, 'x2': 0.4, 'x3': 0.9}

# -------------------------------
# Fuzzy Set Operations
# -------------------------------

# Union: max(A, B)
def fuzzy_union(A, B):
    return {x: max(A[x], B[x]) for x in A}

# Intersection: min(A, B)
def fuzzy_intersection(A, B):
    return {x: min(A[x], B[x]) for x in A}

# Complement: 1 - A
def fuzzy_complement(A):
    return {x: 1 - A[x] for x in A}

# Difference: A - B = min(A, 1 - B)
def fuzzy_difference(A, B):
    return {x: min(A[x], 1 - B[x]) for x in A}

# -------------------------------
# Cartesian Product (Fuzzy Relation)
# -------------------------------

def cartesian_product(A, B):
    relation = {}
    for a in A:
        for b in B:
            relation[(a, b)] = min(A[a], B[b])
    return relation

# -------------------------------
# Max-Min Composition
# -------------------------------

def max_min_composition(R1, R2, X, Y, Z):
    result = {}
    for x in X:
        for z in Z:
            values = []
            for y in Y:
                values.append(min(R1[(x, y)], R2[(y, z)]))
            result[(x, z)] = max(values)
    return result

# -------------------------------
# Execution
# -------------------------------

print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)

print("\nUnion:", fuzzy_union(A, B))
print("Intersection:", fuzzy_intersection(A, B))
print("Complement of A:", fuzzy_complement(A))
print("Difference (A - B):", fuzzy_difference(A, B))

# Relations
R1 = cartesian_product(A, B)
print("\nRelation R1 (A x B):", R1)

# Define another fuzzy set C
C = {'z1': 0.6, 'z2': 0.8, 'z3': 0.3}

R2 = cartesian_product(B, C)
print("\nRelation R2 (B x C):", R2)

# Composition
X = list(A.keys())
Y = list(B.keys())
Z = list(C.keys())

composition = max_min_composition(R1, R2, X, Y, Z)
print("\nMax-Min Composition (R1 ∘ R2):", composition)