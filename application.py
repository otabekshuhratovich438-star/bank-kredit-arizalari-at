applications = []


def add_application(full_name, amount, term_months):
    if not full_name.strip():
        raise ValueError("Mijoz ismi kiritilishi kerak")

    if amount <= 0:
        raise ValueError("Kredit summasi musbat bo'lishi kerak")

    if term_months <= 0:
        raise ValueError("Kredit muddati noto'g'ri")

    application = {
        "id": len(applications) + 1,
        "full_name": full_name,
        "amount": amount,
        "term_months": term_months,
        "status": "Kutilmoqda"
    }

    applications.append(application)
    return application


def list_applications():
    for app in applications:
        print(app)


if __name__ == "__main__":
    add_application("Aliyev Akmal", 50000000, 24)
    add_application("Karimova Malika", 30000000, 12)

    print("Bank kredit arizalari:")
    list_applications()
