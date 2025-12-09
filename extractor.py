import flordb as flor

from extraction.faculty_scraper import scrape_faculty
from extraction.departments import FACULTY_URLS

# TODO: Add more departments
departments = {
    dept: sorted(scrape_faculty(url)) for dept,url in FACULTY_URLS.items()
}

for dept in flor.loop("department", departments):
    names = departments[dept]

    for i in flor.loop("faculty", range(len(names))):
        flor.log("name", names[i])
