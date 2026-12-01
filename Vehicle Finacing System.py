from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path


class Vehicle:
   

    def __init__(self, make: str, model: str, year: str, cost: float) -> None:
        self.make = make.strip()
        self.model = model.strip()
        self.year = year.strip()
        self.cost = cost


class ClientApplication:
    

    def __init__(
        self,
        client_name: str,
        vehicle: Vehicle,
        monthly_income: float,
        expenses: float,
        credit_score: int,
    ) -> None:
        self.client_name = client_name.strip()
        self.vehicle = vehicle
        self.monthly_income = monthly_income
        self.expenses = expenses
        self.credit_score = credit_score

    @property
    def net_income(self) -> float:
        return self.monthly_income - self.expenses


class PaymentPlan(ABC):
    

    plan_label: str = "PAYMENT PLAN"

    def __init__(self, application: ClientApplication) -> None:
        self.app = application

    @abstractmethod
    def evaluate(self) -> dict:
        raise NotImplementedError


class BuyersTermsPlan(PaymentPlan):

    plan_label: str = "BUYER'S TERMS"
    max_duration_months: int = 72

    def evaluate(self) -> dict:
        net = self.app.net_income
        if net <= 0:
            return {
                "approved": False,
                "reason": "Net income must be greater than 0 to calculate payment duration",
            }

        monthly_payment = net
        duration = self.app.vehicle.cost / monthly_payment

        if duration > self.max_duration_months:
            return {
                "approved": False,
                "reason": f"Payment duration exceeds {self.max_duration_months} months",
            }

        return {
            "approved": True,
            "plan_name": self.plan_label,
            "monthly_payment": monthly_payment,
            "duration": duration,
            "duration_fmt": f"{duration:.2f} months",
            "credit_rating": None,
        }


class CreditScorePlan(PaymentPlan):
    

    plan_label: str = "CREDIT SCORE PLAN"

    # Data structure mapping (min_score, duration_months, rating_label)
    TIERS = [
        (750, 60, "Excellent"),
        (650, 48, "Good"),
        (550, 36, "Fair"),
        (0, 24, "Poor"),
    ]

    @staticmethod
    def get_tier_info(credit_score: int) -> tuple[int, str]:
        for min_score, months, rating in CreditScorePlan.TIERS:
            if credit_score >= min_score:
                return months, rating
        return 24, "Poor"

    def evaluate(self) -> dict:
        duration, rating = self.get_tier_info(self.app.credit_score)
        net = self.app.net_income
        monthly_payment = self.app.vehicle.cost / duration

        if net < monthly_payment:
            return {
                "approved": False,
                "reason": "Net income is less than required monthly payment",
            }

        return {
            "approved": True,
            "plan_name": self.plan_label,
            "monthly_payment": monthly_payment,
            "duration": float(duration),
            "duration_fmt": f"{duration} months",
            "credit_rating": rating,
        }


def read_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid number. Please enter a valid numeric value.")


def read_int(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val is not None and val < min_val:
                print(f"Value must be at least {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"Value must be at most {max_val}.")
                continue
            return val
        except ValueError:
            print("Invalid integer. Please enter a whole number.")


def format_receipt(app: ClientApplication, result: dict) -> str:
    lines = [
        "\n========================================",
        "VEHICLE SALE RECEIPT",
        "========================================",
        f"Client Name: {app.client_name}",
        "Vehicle Details:",
        f"Make: {app.vehicle.make}",
        f"Model: {app.vehicle.model}",
        f"Year: {app.vehicle.year}",
        f"Vehicle Cost: ${app.vehicle.cost:.2f}",
        f"Payment Plan: {result['plan_name']}",
    ]
    if result.get("credit_rating"):
        lines.append(f"Credit Rating: {result['credit_rating']}")
    lines.extend([
        f"Monthly Payment: ${result['monthly_payment']:.2f}",
        f"Duration: {result['duration_fmt']}" if result["plan_name"] == "CREDIT SCORE PLAN"
        else f"Estimated Duration: {result['duration_fmt']}",
        "========================================",
        "THANK YOU FOR YOUR PURCHASE",
        "========================================",
    ])
    return "\n".join(lines)


def save_receipt_to_file(receipt_text: str, filepath: str = "vehicle_receipts.txt") -> None:
    """Appends approved receipt text to a local file."""
    path = Path(filepath)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with path.open("a", encoding="utf-8") as file:
        file.write(f"\n--- Recorded: {timestamp} ---{receipt_text}\n")


def print_not_approved(reason: str | None = None) -> None:
    print("\n========================================")
    print("NOT APPROVED")
    if reason:
        print(f"Reason: {reason}")
    print("========================================")


def main() -> None:
    receipt_history: list[dict] = []  # Data structure storing session records

    client_name = input("Enter Client Name: ")
    vehicle_make = input("Enter Vehicle Make: ")
    vehicle_model = input("Enter Vehicle Model: ")
    vehicle_year = input("Enter Vehicle Year: ")

    cost_of_vehicle = read_float("Enter Cost of Vehicle: ")
    monthly_income = read_float("Enter Monthly Income: ")
    expenses = read_float("Enter Expenses: ")
    credit_score = read_int("Enter Credit Score (300-850): ", 300, 850)

    print("\nSelect Payment Option:")
    print("1 - Buyer's Terms")
    print("2 - Credit Score Payment Plan")
    plan_type = input("Enter option: ").strip()

    vehicle = Vehicle(vehicle_make, vehicle_model, vehicle_year, cost_of_vehicle)
    application = ClientApplication(
        client_name=client_name,
        vehicle=vehicle,
        monthly_income=monthly_income,
        expenses=expenses,
        credit_score=credit_score,
    )

    if plan_type == "1":
        plan: PaymentPlan = BuyersTermsPlan(application)
    elif plan_type == "2":
        plan = CreditScorePlan(application)
    else:
        print_not_approved()
        return

    result = plan.evaluate()
    if not result["approved"]:
        print_not_approved(result.get("reason"))
        return

    receipt_text = format_receipt(application, result)
    print(receipt_text)

    save_receipt_to_file(receipt_text)
    receipt_history.append({
        "client": application.client_name,
        "vehicle": f"{application.vehicle.year} {application.vehicle.make} {application.vehicle.model}",
        "plan": result["plan_name"],
        "monthly_payment": round(result["monthly_payment"], 2),
    })
    print(f"\nReceipt saved to vehicle_receipts.txt (Session approved count: {len(receipt_history)})")


if __name__ == "__main__":
    main()