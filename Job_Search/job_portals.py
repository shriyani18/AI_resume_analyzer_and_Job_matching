"""Module for handling job portal integrations"""

from typing import Dict, List
from suggestions import LOCATION_SUGGESTIONS, get_cities_by_state


class JobPortal:
    """Class for searching jobs across multiple job portals"""

    def __init__(self):
        """Initialize job portal URLs and parameters"""
        self.portals = [
            {"name": "LinkedIn", "icon": "fab fa-linkedin", "color": "#0A66C2",
             "url": "https://www.linkedin.com/jobs/search/?keywords={}&location={}&f_E={}", "experience_param": ""},
            {"name": "Naukri", "icon": "fas fa-building", "color": "#FF7555",
             "url": "https://www.naukri.com/{}-jobs-in-{}?experience={}", "experience_param": ""},
            {"name": "Foundit (Monster)", "icon": "fas fa-globe", "color": "#5D3FD3",
             "url": "https://www.foundit.in/srp/results?query={}&locations={}", "experience_param": ""},
            {"name": "FreshersWorld", "icon": "fas fa-graduation-cap", "color": "#003A9B",
             "url": "https://www.freshersworld.com/jobs/jobsearch/{}-jobs-in-{}", "experience_param": ""},
            {"name": "TimesJobs", "icon": "fas fa-briefcase", "color": "#003A9B",
             "url": "https://www.timesjobs.com/candidate/job-search.html?searchType=personalizedSearch&from=submit&txtKeywords={}&txtLocation={}", "experience_param": ""},
            {"name": "Instahyre", "icon": "fas fa-user-tie", "color": "#003A9B",
             "url": "https://www.instahyre.com/{}-jobs-in-{}", "experience_param": ""},
            {"name": "Indeed", "icon": "fas fa-search-dollar", "color": "#003A9B",
             "url": "https://in.indeed.com/jobs?q={}&l={}&explvl={}", "experience_param": ""}
        ]

    def get_portal_list(self) -> List[Dict]:
        """Get list of available job portals"""
        return self.portals

    def format_query(self, query: str) -> str:
        """Format query string for URLs"""
        return query.replace(" ", "+")

    def format_location(self, location: str) -> str:
        """Format location string for URLs"""
        if not location:
            return ""

        location = location.strip()
        is_state = any(
            loc.get("type") == "state" and loc.get("text").lower() == location.lower()
            for loc in LOCATION_SUGGESTIONS
        )

        if is_state:
            cities = get_cities_by_state(location)
            if cities:
                location = cities[0]["text"]

        return location.lower().replace(" ", "-")

    def format_job_title(self, title: str) -> str:
        """Format job title for URLs"""
        title = title.lower().replace("developer", "").replace("engineer", "").strip()
        return title.replace(" ", "-").strip("-")

    def format_experience(self, experience: str) -> tuple:
        """Format experience for different job portals"""
        if not experience or experience == "all":
            return "", "0", "0", "entry"

        try:
            if isinstance(experience, dict):
                exp_id = experience.get("id", "all")
                if exp_id == "all":
                    return "", "0", "0", "entry"

                exp_min, exp_max = ("0", "1")
                if "-" in exp_id:
                    exp_min, exp_max = exp_id.split("-")
                    if exp_max == "+":
                        exp_max = "15"

                exp_level = {
                    "fresher": "0", "0-1": "0", "1-3": "1", "3-5": "2",
                    "5-7": "3", "7-10": "4", "10+": "5"
                }.get(exp_id, "0")

                return exp_level, exp_min, exp_max, "entry" if exp_min == "0" else "experienced"

            return "", "0", "0", "entry"

        except Exception as e:
            print(f"Error formatting experience: {str(e)}")
            return "", "0", "0", "entry"

    def get_experience_param(self, portal_name, experience):
        """Get experience parameter for specific portal"""
        exp_id = experience.get("id", "all")

        if exp_id == "all":
            return "" if portal_name != "Indeed" else "entry_level"

        mapping = {
            "Foundit (Monster)": {
                "fresher": "&experienceRanges=0~0", "0-1": "&experienceRanges=0~1",
                "1-3": "&experienceRanges=1~3", "3-5": "&experienceRanges=3~5",
                "5-7": "&experienceRanges=5~7", "7-10": "&experienceRanges=7~10",
                "10+": "&experienceRanges=10~50"
            },
            "Naukri": {
                "fresher": "0", "0-1": "0-1", "1-3": "1-3", "3-5": "3-5",
                "5-7": "5-7", "7-10": "7-10", "10+": "10-50"
            },
            "LinkedIn": {
                "fresher": "1", "0-1": "1", "1-3": "2", "3-5": "2",
                "5-7": "3", "7-10": "3", "10+": "4"
            },
            "Indeed": {
                "fresher": "entry_level", "0-1": "entry_level",
                "1-3": "mid_level", "3-5": "mid_level",
                "5-7": "senior_level", "7-10": "senior_level", "10+": "senior_level"
            }
        }

        return mapping.get(portal_name, {}).get(exp_id, "")

    def search_jobs(self, job_title, location, experience=None):
        """Search jobs across multiple portals"""
        if not experience:
            experience = {"id": "all", "text": "All Levels"}

        results = []

        for portal in self.portals:
            name = portal["name"]

            # Format job title
            formatted_job = {
                "Foundit (Monster)": job_title.replace(" ", "+"),
                "Naukri": self.format_job_title(job_title),
                "Glassdoor": job_title.replace(" ", "+"),
                "LinkedIn": job_title.replace(" ", "%20"),
                "Indeed": job_title.replace(" ", "%20"),
                "TimesJobs": job_title.replace(" ", "%20"),
                "FreshersWorld": job_title.lower().replace(" ", "-"),
                "Instahyre": job_title.lower().replace(" ", "-")
            }.get(name, job_title)

            # Format location
            formatted_location = {
                "Foundit (Monster)": location.replace(" ", "+") if location else "India",
                "Naukri": self.format_location(location) if location else "india",
                "Glassdoor": location if location else "India",
                "LinkedIn": location.replace(" ", "%20") if location else "India",
                "Indeed": location.replace(" ", "%20") if location else "India",
                "TimesJobs": location if location else "India",
                "FreshersWorld": location.lower().replace(" ", "-") if location else "india",
                "Instahyre": location.lower().replace(" ", "-") if location else "india"
            }.get(name, location if location else "India")

            exp_param = self.get_experience_param(name, experience)

            try:
                if name == "Foundit (Monster)":
                    url = portal["url"].format(formatted_job, formatted_location)
                    if exp_param:
                        url += exp_param
                elif name in ["Naukri", "LinkedIn", "Indeed"]:
                    url = portal["url"].format(formatted_job, formatted_location, exp_param)
                elif name == "Glassdoor":
                    url = portal["url"].format(formatted_location, formatted_job)
                else:
                    url = portal["url"].format(formatted_job, formatted_location)

                results.append({
                    "portal": name,
                    "icon": portal["icon"],
                    "color": portal["color"],
                    "title": f"{job_title} jobs in {location if location else 'India'}",
                    "url": url
                })
            except Exception as e:
                print(f"Error creating URL for {name}: {str(e)}")
                continue

        return results
