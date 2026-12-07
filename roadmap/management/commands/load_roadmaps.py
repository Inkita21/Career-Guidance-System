from django.core.management.base import BaseCommand
from roadmap.models import CareerRoadmap


class Command(BaseCommand):
    help = "Load career roadmap data"

    def handle(self, *args, **kwargs):

        roadmaps = {
            "Python Developer": [
                ("Learn Python Basics", "Variables, data types, loops and functions.", "2 Weeks"),
                ("Learn OOP", "Classes, objects and inheritance.", "2 Weeks"),
                ("Learn Django", "Build web applications using Django.", "3 Weeks"),
                ("Learn MySQL", "Database design and queries.", "2 Weeks"),
                ("Build Projects", "Create real-world Python projects.", "4 Weeks"),
                ("Prepare for Interviews", "Practice coding and interview questions.", "2 Weeks"),
            ],

            "Full Stack Developer": [
                ("Learn HTML and CSS", "Create and style web pages.", "2 Weeks"),
                ("Learn JavaScript", "Understand programming for websites.", "3 Weeks"),
                ("Learn Python", "Learn backend programming.", "3 Weeks"),
                ("Learn Django", "Develop backend applications.", "3 Weeks"),
                ("Learn MySQL", "Manage databases.", "2 Weeks"),
                ("Build Projects", "Develop a complete full-stack website.", "4 Weeks"),
            ],

            "Software Tester": [
                ("Learn Software Testing Basics", "Understand SDLC and STLC.", "2 Weeks"),
                ("Learn Manual Testing", "Practice test cases and bug reports.", "3 Weeks"),
                ("Learn SQL", "Practice database testing.", "2 Weeks"),
                ("Learn API Testing", "Understand API testing.", "2 Weeks"),
                ("Learn Automation Testing", "Practice Selenium or Playwright.", "4 Weeks"),
                ("Prepare for Interviews", "Practice testing interview questions.", "2 Weeks"),
            ],

            "UI/UX Designer": [
                ("Learn Design Fundamentals", "Understand colours, typography and layouts.", "2 Weeks"),
                ("Learn Figma", "Practice interface design.", "2 Weeks"),
                ("Study UX Principles", "Understand user experience.", "3 Weeks"),
                ("Create Projects", "Design websites and mobile applications.", "4 Weeks"),
                ("Build Portfolio", "Showcase your design work.", "2 Weeks"),
            ],

            "Data Analyst": [
                ("Learn Excel", "Practice formulas and data handling.", "2 Weeks"),
                ("Learn SQL", "Query and manage databases.", "3 Weeks"),
                ("Learn Python", "Learn data analysis libraries.", "3 Weeks"),
                ("Learn Power BI", "Create interactive dashboards.", "3 Weeks"),
                ("Build Projects", "Analyze real-world datasets.", "3 Weeks"),
            ],

            "Digital Marketing Executive": [
                ("Learn Marketing Basics", "Understand digital marketing concepts.", "2 Weeks"),
                ("Learn SEO", "Practice search engine optimization.", "3 Weeks"),
                ("Learn Social Media Marketing", "Manage social media campaigns.", "2 Weeks"),
                ("Learn Google Analytics", "Analyze website performance.", "2 Weeks"),
                ("Build Portfolio", "Create marketing projects.", "3 Weeks"),
            ],

            "Graphic Designer": [
                ("Learn Design Basics", "Study colours, shapes and typography.", "2 Weeks"),
                ("Learn Photoshop", "Practice image editing.", "3 Weeks"),
                ("Learn Illustrator", "Create vector graphics.", "3 Weeks"),
                ("Create Projects", "Design posters and branding materials.", "3 Weeks"),
                ("Build Portfolio", "Showcase your designs.", "2 Weeks"),
            ],

            "Teacher": [
                ("Learn Subject Fundamentals", "Develop strong subject knowledge.", "4 Weeks"),
                ("Learn Communication Skills", "Improve speaking and explanation skills.", "2 Weeks"),
                ("Learn Teaching Methods", "Understand teaching techniques.", "3 Weeks"),
                ("Practice Teaching", "Conduct demonstration classes.", "3 Weeks"),
                ("Prepare for Interviews", "Practice teaching interviews.", "2 Weeks"),
            ],

            "Business Analyst": [
                ("Learn Business Fundamentals", "Understand business processes.", "2 Weeks"),
                ("Learn Excel", "Practice data analysis.", "2 Weeks"),
                ("Learn SQL", "Understand database queries.", "3 Weeks"),
                ("Learn Requirement Analysis", "Practice gathering requirements.", "3 Weeks"),
                ("Build Projects", "Prepare business case studies.", "3 Weeks"),
            ],

            "Cyber Security Analyst": [
                ("Learn Networking Basics", "Understand computer networks.", "3 Weeks"),
                ("Learn Linux", "Practice Linux commands.", "2 Weeks"),
                ("Learn Security Fundamentals", "Understand cybersecurity concepts.", "3 Weeks"),
                ("Practice Security Labs", "Practice in authorized learning environments.", "4 Weeks"),
                ("Prepare for Interviews", "Study security concepts and scenarios.", "2 Weeks"),
            ],
        }

        category_map = {
            "Python Developer": "Technical",
            "Full Stack Developer": "Technical",
            "Software Tester": "Technical",
            "UI/UX Designer": "Creative",
            "Data Analyst": "Analytical",
            "Digital Marketing Executive": "Business",
            "Graphic Designer": "Creative",
            "Teacher": "Communication",
            "Business Analyst": "Business",
            "Cyber Security Analyst": "Technical",
        }

        for career, steps in roadmaps.items():
            category = category_map[career]

            for number, step in enumerate(steps, start=1):
                title, description, duration = step

                CareerRoadmap.objects.update_or_create(
                    career_title=career,
                    step_number=number,
                    defaults={
                        "category": category,
                        "step_title": title,
                        "description": description,
                        "duration": duration,
                    }
                )

        self.stdout.write(
            self.style.SUCCESS("Career roadmaps loaded successfully!")
        )