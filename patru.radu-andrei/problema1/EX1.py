import employee


class Manager(employee.Employee):
    mgr_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks.update(task)
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        print("Task values:", list(self.tasks.values()))


if __name__ == "__main__":
    #X = len("Radu-Andrei")=11 -> X%6=5 (afiseaza doar valorile de taskuri)
    #Y = len("Patru")=5 -> Y/5=1 obiect Manager, Y/6 = 0.83 -> 1 task
    M1 = Manager(
        "Radu",
        6500,
        {"Testare modul": "Pending"},
        "Team Lead",
        "E05_Patru_Chitimus",
    )

    M1.display_employee()
    employee.emp1.display_employee()

    print("empCount (Employee):", employee.emp1.empCount)
    print("empCount (Manager):", M1.empCount)
    print("mgr_count (Manager):", M1.mgr_count)