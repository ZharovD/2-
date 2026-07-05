import copy

class Node():
    def calculate():
        pass

class ValueNode(Node):
    def __init__(self, value):
        self.value = value

    def calculate(self):
        return self.value

class OperationNode(Node):
    def __init__(self, left, right):
        self.right = right
        self.left = left

class ConjunctionNode(OperationNode):
    def calculate(self):
        #print("c", self.left, self.right)
        return self.right.calculate() * self.left.calculate()

class DisjunctionNode(OperationNode):
    def calculate(self):
        #print("d", self.left, self.right)
        if self.right.calculate() == 1 and self.left.calculate() == 1:
            return 1
        return self.right.calculate() + self.left.calculate()

class EquivalentNode(OperationNode):
    def calculate(self):
        #print("e", self.left, self.right)
        if self.right.calculate() == self.left.calculate():
            return 1
        return 0

class ImplicationNode(OperationNode):
    def calculate(self):
        #print("i", self.left, self.right)
        if self.right.calculate() == 0 and self.left.calculate() == 1:
            return 0
        return 1

def solving_the_equation(u):
    if len(u) != len(decision_table[0]) - 1:
        for i in range(2):
            solving_the_equation(u + str(i))
    else:
        decision_table.append(list(u))

def build(equation):
    m1, m2 = 1, 0
    while m1 != m2:
        level = 0
        levels = []
        for i in range(len(equation)):
            if equation[i] == '(':
                level += 1
                levels.append(level)
            elif equation[i] == ')':
                levels.append(level)
                level -= 1
            else:
                levels.append(level)
        u = 1
        k = []
        for i in range(len(equation)):
            if i != len(equation) - 1:
                if levels[i] == levels[i + 1]:
                    u += 1
                else:
                    k.append([u, i - u + 1])
                    u = 1
        k.append([u, i - u + 1])
        m1, m2 = max(levels), min(levels)
        for i in range(len(k) - 1, -1, -1):
            if k[i][0] >= 5 and levels[k[i][1]] == m1:
                o = f(equation[k[i][1]: k[i][0] + k[i][1]].replace("(", "").replace(")", ""), 0).calculate()
                equation = list(equation)
                for j in range(k[i][0] - 1):
                    equation.pop(k[i][1] + 1)
                equation[k[i][1]] = str(o)
                equation = "".join(equation)
    return f(equation, 0).calculate()

def f(a, q):
    operations = "=-+*"
    if q > 3:
        return ValueNode(int(a))
    elif isinstance(a, ImplicationNode | EquivalentNode | DisjunctionNode | ConjunctionNode):
        return a
    if operations[q] in a:
        a = a.split(operations[q])
        l = len(a) - 1
        for i in range(l):
            if q == 0:
                a[1] = EquivalentNode(f(a[0], q + 1), f(a[1], q + 1))
            elif q == 1:
                a[1] = ImplicationNode(f(a[0], q + 1), f(a[1], q + 1))
            elif q == 2:
                a[1] = DisjunctionNode(f(a[0], q + 1), f(a[1], q + 1))
            elif q == 3:
                a[1] = ConjunctionNode(f(a[0], q + 1), f(a[1], q + 1))
            a.pop(0)
        return a[0]
    elif q != 3:
        return f(a, q + 1)
    else:
        return ValueNode(int(a))

def auxiliary_function(equation, a1, a2):
    for i in range(len(a1)):
        equation = equation.replace(a2[i], a1[i])
    return equation

def z(v, w, t, o, k, l1, l2):
    if l1 == l2:
        if len(k) == len(t):
            sett.add(k)
        for i in range(len(v)):
            if (w[i] == v[-len(o)] or v[-len(o)] == "-") and t[i] in o:
                y = o.copy()
                y.remove(t[i])
                z(v, w, t, y, k + t[i], l1, l2)

def main_function(equation):
    global decision_table
    decision_table = [[]]
    for i in range(len(equation)):
        if equation[i] not in "10()+-*=" and equation[i] not in decision_table[0]:
            decision_table[0].append(equation[i])
    decision_table[0].append("F")
    solving_the_equation("")
    for i in range(len(decision_table) - 1):
        decision_table[i + 1].append(str(build(auxiliary_function(equation, decision_table[i + 1], decision_table[0]))))
    p = set()
    q = [["0", "1", "1", "1", "1"], ["0", "1", "0", "0", "1"], ["0", "1", "0", "1", "1"]]
    for i in range(len(q)):
        global sett
        sett = set()
        for j in range(len(decision_table) - 1):
            z(q[i][0:-1], decision_table[j + 1][0:-1], decision_table[0].copy()[0:-1], decision_table[0].copy()[0:-1], "", q[i][-1], decision_table[j + 1][-1])
        if len(p) == 0:
            p = sett
        elif len(p) != 0 and len(sett) != 0:
            p = p & sett
    print(p)

main_function("((x*y)+(y*z))=((x-w)*(w-z))")
