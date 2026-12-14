import employee
from EX1 import Manager


def test_mostenire_employee():
    """Confirma ca Manager mosteneste clasa Employee"""
    mngr = Manager("Ionut", 5600, {"Configurare mediu": "New"}, "QA", "E05_Patru_Chitimus")
    assert isinstance(mngr, employee.Employee)
    assert isinstance(mngr, Manager)


def test_initializare_campuri_manager():
    """Verifica salvarea corecta a numelui, salariului, pozitiei, departamentului si taskului"""
    mngr = Manager("Marcel", 6500, {"Optimizare cod": "In progress"}, "Dev", "E05_Patru_Chitimus")
    assert mngr.name == "Marcel"
    assert mngr.salary == 6500
    assert mngr.position == "Dev"
    assert mngr.department == "E05_Patru_Chitimus"
    assert mngr.tasks == {"Optimizare cod": "In progress"}
    assert len(mngr.tasks) == 1


def test_afisare_doar_valori_taskuri(capsys):
    """Pentru X%6=5, metoda display_employee tipareste doar valorile taskurilor"""
    mngr = Manager("Teodor", 9000, {"Validare cerinte": "Completed"}, "Team Lead", "E05_Patru_Chitimus")
    mngr.display_employee()
    iesire = capsys.readouterr().out
    assert "Completed" in iesire
    assert "Teodor" not in iesire
    assert "9000" not in iesire
    assert "Validare cerinte" not in iesire


def test_actualizare_contoare_clasa():
    """Verifica incrementarea cu +1 pentru mgr_count si empCount la crearea unui Manager"""
    nr_manageri_inainte = Manager.mgr_count
    nr_angajati_inainte = employee.Employee.empCount

    mngr = Manager("Diana", 9800, {"Organizare sprint": "New"}, "Scrum Master", "E05_Patru_Chitimus")
    assert Manager.mgr_count == nr_manageri_inainte + 1
    assert mngr.empCount == nr_angajati_inainte + 1
    assert employee.emp1.empCount == mngr.empCount


def test_modificare_salariu_mostenita():
    """Verifica functionarea metodei update_salary mostenite din clasa Employee"""
    mngr = Manager("Alex", 5900, {"Documentare API": "Pending"}, "Support", "E05_Patru_Chitimus")
    mngr.update_salary(7000)
    assert mngr.salary == 7000