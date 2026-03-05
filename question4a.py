import math
def recursion_tree(n):
    level = 0
    total_cost = 0
    original_n = n

    file = open("recursion_tree_output.txt", "w")

    header = (
        "Recursion Tree Analysis for T(n) = 2T(n/2) + n^2\n"
        "------------------------------------------------------------\n"
        "Level | Nodes | Subproblem Size | Cost/Node | Total Level Cost\n"
        "------------------------------------------------------------\n"
    )
    print(header)
    file.write(header)
    while n >= 1:
        nodes = 2 ** level
        subproblem_size = n
        cost_per_node = subproblem_size ** 2
        level_cost = nodes * cost_per_node

        row = f"{level:^5} | {nodes:^5} | {subproblem_size:^15} | {cost_per_node:^9} | {level_cost:^16}\n"
        print(row)
        file.write(row)

        total_cost += level_cost

        n = n // 2
        level += 1

    footer = (
        "------------------------------------------------------------\n"
        f"Total Cost T({original_n}) = {total_cost}\n"
        f"Time Complexity: O(n^2)\n"
    )
    print(footer)
    file.write(footer)
    file.close()

if __name__ == "__main__":
    n = int(input("Enter the value of n (power of 2 preferred): "))
    recursion_tree(n)
