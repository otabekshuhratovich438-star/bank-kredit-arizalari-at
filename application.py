applications = []


def add_application(full_name, amount, term_months):
    application = {
        "id": len(applications) + 1,
        "full_name": full_name,
        "amount": amount,
        "term_months": term_months
    }

    applications.append(application)
    return application


if __name__ == "__main__":
    result = add_application(
        "Aliyev Akmal",
        50000000,
        24
    )

    print("Kredit arizasi yaratildi:")
    print(result)
