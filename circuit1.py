import numpy as np

# ساخت ماتریس ادمیتانس
def make_Y(n_nodes, resistors):
    Y = np.zeros((n_nodes-1, n_nodes-1))

    for n1, n2, R in resistors:
        g = 1 / R

        if n1 != 0:
            Y[n1-1, n1-1] += g
        if n2 != 0:
            Y[n2-1, n2-1] += g
        if n1 != 0 and n2 != 0:
            Y[n1-1, n2-1] -= g
            Y[n2-1, n1-1] -= g

    return Y


# ساخت بردار جریان گره‌ها
def make_I(n_nodes, sources):
    I = np.zeros(n_nodes-1)

    for node, val in sources:
        if node != 0:
            I[node-1] += val

    return I


# حل ولتاژ گره‌ها
def solve_nodes(n_nodes, resistors, sources):
    Y = make_Y(n_nodes, resistors)
    I = make_I(n_nodes, sources)

    V_unknown = np.linalg.solve(Y, I)

    V = {0: 0}
    for i in range(len(V_unknown)):
        V[i+1] = V_unknown[i]

    return V


# محاسبه جریان شاخه‌ها
def branch_currents(resistors, V):
    I_br = []
    for n1, n2, R in resistors:
        I = (V[n1] - V[n2]) / R
        I_br.append((n1, n2, I))
    return I_br


# ===== مثال تست مدار =====
if __name__ == "__main__":
    nodes = 4

    resistors = [
        (1, 0, 10),
        (1, 2, 5),
        (2, 3, 8),
        (3, 0, 20)
    ]

    current_sources = [
        (1, 2),
        (3, -1)
    ]

    V = solve_nodes(nodes, resistors, current_sources)
    Ibranches = branch_currents(resistors, V)

    print("Node Voltages:")
    for k in V:
        print(f"V{k} = {V[k]:.3f} V")

    print("\nBranch Currents:")
    for item in Ibranches:
        print(item)
