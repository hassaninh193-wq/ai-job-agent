companies = [
    {
        "name": "Pasticceria Delis",
        "country": "Italy",
        "job": "bakery",
        "website": "https://www.pasticceriadelis.it"
    },
    {
        "name": "Romanian Bakery Company",
        "country": "Romania",
        "job": "bakery",
        "website": "https://example.com"
    }
]


def search_jobs(job, country):
    results = []

    for company in companies:
        if (
            job.lower() in company["job"].lower()
            and country.lower() in company["country"].lower()
        ):
            results.append(company)

    return results
