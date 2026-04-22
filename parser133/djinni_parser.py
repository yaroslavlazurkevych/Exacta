from bs4 import BeautifulSoup  # type: ignore

def parse_job_card(html) -> None:
    page = BeautifulSoup(html, 'html.parser')
    job_cards = page.find_all('div', attrs={'class': 'job-item card-link fs-5 mb-4 rounded-2 p-2'})
    job_titles = []

    for job_card in job_cards:
        company_name = job_card.find('span', class_='text-gray-800').string
        job_title = job_card.find('h2', class_='job-item__position').string
        salary_tag = job_card.find('span', {'class': 'text-body-tertiary fw-medium', 'data-toggle': 'tooltip', 'title': '', 'data-original-title': 'Рівень зарплати відносно інших вакансій: $ — нижче середнього, $$ — середній, $$$ — вище середнього, $$$$ — найвищий'}).text.strip()
        company_salary = salary_tag.get_text(strip=True) if salary_tag else None
        job_titles.append({
            'company_name': company_name,
            'job_title': job_title,
            'company_salary': company_salary})
    print('\n', job_titles)
        
    return job_titles

names = print('hello')