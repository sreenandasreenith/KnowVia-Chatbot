# Knowvia - Combined Academic Resources and KTU Activity Points Chatbot
# This file combines the academic-resource chatbot and the KTU activity-points chatbot.

def physics():
    print("Knowvia : Available resources\n1) Optics\n2) Laser\n3) Semiconductor physics\n4) Semiconductor Devices")

    user_input = input("You : ")

    if "1" in user_input.lower() or "optics" in user_input.lower():
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ")

        if "video" in user_input.lower():
            print("Knowvia : YouTube channels\nLearn with Thasni\nSajeev Mohan 4 U\nLearnino Btech")

        elif "books" in user_input.lower():
            print("Knowvia :")
            print("Knowvia : 1) Introduction to Optics and Laser in Engineering - Laufer\n2) Modern Optical Engineering - Smith\n3) Photonics - Optical Electronics in Modern Communication")
            print("Knowvia : All the books are in technical library 9R, Ground floor")

        else:
            print("Knowvia : Invalid input")
            physics()

    elif "2" in user_input.lower() or "laser" in user_input.lower():
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ")

        if "video" in user_input.lower():
            print("Knowvia : YouTube channels\nLokesh Physics Academy\nSajeev Mohan 4 U\nLearnino Btech\nPhysics Jessy")

        elif "books" in user_input.lower():
            print("Knowvia : 1) Laser Electronics - Verdayen\n2) Laser Fundamentals - Silfvast\n3) Industrial Lasers and Their Applications - Luxon Parker\n4) Lasers and Non Linear Optics - Laud")
            print("Knowvia : All the books are in technical library 9R, Ground floor")

        else:
            print("Knowvia : Invalid input")
            physics()

    elif "3" in user_input.lower() or ("semiconductor" in user_input.lower() and "physics" in user_input.lower()):
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ")

        if "video" in user_input.lower():
            print("Knowvia : YouTube channels\nLearnino Btech\nEngineering Physics by Sanjiv\nShastra Technical Institute\nPhysics Jessy")

        elif "books" in user_input.lower():
            print("Knowvia : 1) Physics for Engineers - Verma\n2) Lectures on Physics - The Feynman\n3) Engineering Physics - B.K. Panday\n4) Engineering Physics - Josh")
            print("Knowvia : All the books are in technical library 44L, First floor")

        else:
            print("Knowvia : Invalid input")
            physics()

    elif "4" in user_input.lower() or ("semiconductor" in user_input.lower() and "device" in user_input.lower()):
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ")

        if "video" in user_input.lower():
            print("Knowvia : YouTube channels\nEngineering Physics by Sanjiv\nShastra Technical Institute\nLearnino Btech\nPhysics Jessy")

        elif "books" in user_input.lower():
            print("Knowvia : 1) Physics for Engineering - Verma\n2) Lectures on Physics - The Feynman\n3) Engineering Physics - B.K. Panday\n4) Engineering Physics - Josh")
            print("Knowvia : All the books are in technical library 44L, First floor")

        else:
            print("Knowvia : Invalid input")
            physics()


def mathematics():
    print("Knowvia : Available Resources\n1) Linear Algebra\n2) Differential Equation\n3) Laplace Theorem")

    user_input = input("You : ").lower()

    if "1" in user_input or "linear algebra" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube channels")
            print("Knowvia : 1) RVS Maths Academy\n2) Sarath's Maths Class Room\n3) Pradeep Giri Academy\n4) Btech Mathematics")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Engineering Mathematics Volume 2 - Babu Ram\n2) Mathematical Techniques - D.W. Jordan & P. Smith\n3) Advanced Engineering Mathematics - Kreyszig\n4) Advanced Modern Engineering Mathematics - Glyn James")

        else:
            print("Knowvia : Invalid input")

    elif "2" in user_input or "differential equation" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube channels")
            print("Knowvia : 1) Pradeep Giri Academy\n2) RVS Maths Academy\n3) Btech Mathematics\n4) Sarath's Maths Class Room")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Elementary Differential Equations and Boundary Value Problems - Boyce & DiPrima\n2) Differential Equations - Ross\n3) Differential Equations and Their Applications - Zafar Ahsan\n4) Differential Equations - Ayres")

        else:
            print("Knowvia : Invalid input")

    elif "3" in user_input or "laplace" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube channels")
            print("Knowvia : 1) Learn with Josy Vaidyan\n2) RVS Maths Academy\n3) Btech Mathematics\n4) Girish Physics")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) The Laplace Transforms - Schiff\n2) Engineering Mathematics - Koneru Sarveswara Rao\n3) Advanced Engineering Mathematics - R.K. Jain & S.R.K. Iyengar\n4) Advanced Engineering Mathematics - Dr. A.B. Mathur & V.P. Jaggi")

        else:
            print("Knowvia : Invalid input")

    else:
        print("Knowvia : Invalid input")
        mathematics()


def ATP():
    print("Knowvia : Available Resources\n1) Module 1\n2) Module 2\n3) Module 3\n4) Module 4")

    user_input = input("You : ").lower()

    if "1" in user_input or "module 1" in user_input:
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : YouTube channels\n1) Tech Talkz\n2) IMP Learn\n3) Franklin's Lectures - Engineering")

        elif "book" in user_input:
            print("Knowvia : Reference Books\n1) Introduction to Computation and Programming Using Python - Guttag\n2) Fundamentals of Python - Lambert, Juneja\n3) Exploring Python - Budd")

        else:
            print("Knowvia : Invalid input")
            ATP()

    elif "2" in user_input or "module 2" in user_input:
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : YouTube channels\n1) Tech Talkz\n2) IMP Learn\n3) Franklin's Lectures - Engineering\n4) Bhushara Abdulrahim")

        elif "book" in user_input:
            print("Knowvia : Reference Books\n1) Introduction to Algorithms - Cormen, Leiserson\n2) Algorithms - Sedgewick, Wayne\n3) Design and Analysis of Algorithms - V. V. Muniswar\n4) Fundamentals of Python - Lambert, Juneja")

        else:
            print("Knowvia : Invalid input")
            ATP()

    elif "3" in user_input or "module 3" in user_input:
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : YouTube channels\n1) Tech Talkz\n2) IMP Learn\n3) Franklin's Lectures - Engineering")

        elif "book" in user_input:
            print("Knowvia : Reference Books\n1) Introduction to Computation and Programming Using Python - Guttag\n2) Fundamentals of Python - Lambert, Juneja\n3) Exploring Python - Budd")

        else:
            print("Knowvia : Invalid input")
            ATP()

    elif "4" in user_input or "module 4" in user_input:
        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : YouTube channels\n1) Tech Talkz\n2) IMP Learn\n3) Franklin's Lectures - Engineering")

        elif "book" in user_input:
            print("Knowvia : Reference Books\n1) Introduction to Computation and Programming Using Python - Guttag\n2) Fundamentals of Python - Lambert, Juneja\n3) Exploring Python - Budd")

        else:
            print("Knowvia : Invalid input")
            ATP()

    else:
        print("Knowvia : Invalid input")
        ATP()


def EG():
    print("Knowvia : Available Resources\n1) Module 1\n2) Module 2\n3) Module 3\n4) Module 4")

    user_input = input("You : ").lower()

    if ("1" in user_input or "module 1" in user_input or
        "2" in user_input or "module 2" in user_input or
        "3" in user_input or "module 3" in user_input or
        "4" in user_input or "module 4" in user_input):

        print("Knowvia : Do you want reference videos or books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : YouTube Channels\n1) Engineering Graphics by Nithin\n2) Franklin's Lectures - Engineering\n3) Manas Patnaik\n4) Mechanical Engineering Classroom")

        elif "book" in user_input:
            print("Knowvia : Reference Books\n1) Engineering Graphics for Degree - John\n2) Engineering Graphics - K. C. John\n3) Engineering Graphics - Varghese\n4) Engineering Drawing and Graphics - K. Venugopal")

        else:
            print("Knowvia : Invalid input")
            EG()

    else:
        print("Knowvia : Invalid input")
        EG()


def electronics():
    print("Knowvia : Available Electronics Resources\n1) Introduction to Electronic Devices\n2) Modern Electronics and Applications")

    user_input = input("You : ").lower()

    if "1" in user_input or "introduction" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube Channels\n1) Gautam Varde\n2) Shastra Technical Institute\n3) Engineering Funda\n4) Bulb and Breaker")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Basic Electronics - Pearson\n2) Electronics Fundamentals and Applications - D. Chattopadhyay & P.C. Rakshit\n3) Principles of Electronic Materials and Devices\n4) Foundations of Electronics - Pearson")

        else:
            print("Knowvia : Invalid input")

    elif "2" in user_input or "module2" in user_input or "modern electronics" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube Channels\n1) Gautam Varde\n2) Shastra Technical Institute\n3) Engineering Funda\n4) Bulb and Breaker")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Electronics Fundamentals and Applications - D. Chattopadhyay & P.C. Rakshit\n2) Electronics in Industry - Chute Chute\n3) Principles of Electronic Materials and Devices")

        else:
            print("Knowvia : Invalid input")

    else:
        print("Knowvia : Invalid input")
        electronics()


def electrical():
    print("Knowvia : Available Electrical Resources\n1) Elementary Concepts of DC Electric Circuits\n2) AC Fundamentals")

    user_input = input("You : ").lower()

    if "1" in user_input or "dc" in user_input or "elementary" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube Channels\n1) Bulb and Beaker\n2) KTU ECE Classroom\n3) Shastra Technical Institute\n4) Sreenath Vadassery")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Basic Electrical and Electronics Engineering - Pearson\n2) A Course in Electrical Technology - J.B. Gupta\n3) Introduction to Electrical Engineering - Premlet & Imthias\n4) Electrical Engineering: Principles and Applications - Hambley")

        else:
            print("Knowvia : Invalid input")

    elif "2" in user_input or "ac" in user_input:
        print("Knowvia : Do you want lecture videos or reference books?")
        user_input = input("You : ").lower()

        if "video" in user_input:
            print("Knowvia : Here are the reference video channels")
            print("Knowvia : YouTube Channels\n1) Bulb and Beaker\n2) KTU ECE Classroom\n3) Shastra Technical Institute\n4) Sreenath Vadassery")

        elif "book" in user_input:
            print("Knowvia : Here are the reference books")
            print("Knowvia : 1) Basic Electrical and Electronics Engineering - Pearson\n2) A Course in Electrical Technology - J.B. Gupta\n3) Introduction to Electrical Engineering - Premlet & Imthias\n4) Electrical Engineering: Principles and Applications - Hambley")

        else:
            print("Knowvia : Invalid input")

    else:
        print("Knowvia : Invalid input")
        electrical()


def BEE():
    print("Do you want electrical or electronics?")
    user_input = input("You : ").lower()
    if "electrical" in user_input :
        electrical()
    elif "electronic" in user_input:
        electronics()
    else:
        print("Invalid input")
        BEE()



def activity_response(user_message):
    message = user_message.lower().strip()

    if any(word.lower() in message for word in ["sports", "arts", "games"]):
        print("""Evidence Required: Certificates issued by
the hosting college, the University, the Dean
(Student Affairs), the College Union Advisor,
the staff-in-charge of the event, or recognized
professional bodies.""")
        print("Is it participation, winning, or team event?")
        user_input = input("You: ").lower().strip()
        if "participation" in user_input:
            print("Choose level: 1) College  2) Zonal  3) State  4) National  5) International")
            level = input("You: ").lower().strip()
            if "1" in level or "college" in level: print("Knowvia: Activity points = 1")
            elif "2" in level or "zonal" in level: print("Knowvia: Activity points = 5")
            elif "3" in level or "state" in level: print("Knowvia: Activity points = 10")
            elif "4" in level or "national" in level: print("Knowvia: Activity points = 20")
            elif "5" in level or "international" in level: print("Knowvia: Activity points = 40")
            else: print("Knowvia: Invalid input")
        elif "winner" in user_input or "win" in user_input:
            print("Choose level: 1) College  2) Zonal  3) State  4) National  5) International")
            level = input("You: ").lower().strip()
            if "1" in level or "college" in level: print("Knowvia: Activity points = 5")
            elif "2" in level or "zonal" in level: print("Knowvia: Activity points = 10")
            elif "3" in level or "state" in level: print("Knowvia: Activity points = 20")
            elif "4" in level or "national" in level: print("Knowvia: Activity points = 40")
            elif "5" in level or "international" in level: print("Knowvia: Activity points = 40")
            else: print("Knowvia: Invalid input")
        elif "team" in user_input:
            print("Choose level: 1) College  2) Zonal  3) State  4) National  5) International")
            level = input("You: ").lower().strip()
            if "1" in level or "college" in level: print("Knowvia: Activity points = 3")
            elif "2" in level or "zonal" in level: print("Knowvia: Activity points = 5")
            elif "3" in level or "state" in level: print("Knowvia: Activity points = 15")
            elif "4" in level or "national" in level: print("Knowvia: Activity points = 30")
            elif "5" in level or "international" in level: print("Knowvia: Activity points = 40")
            else: print("Knowvia: Invalid input")
        else:
            print("Knowvia: Please enter participation, winner, or team.")

    elif any(word.lower() in message for word in ["article", "essay", "poem", "technical notes", "college magazine"]):
        print("""Evidence Required: Copy of the publication or a certification
from the Editorial Committee.""")
        print("""Knowvia: 5 Points
Limited to a maximum of 5 points per magazine
published in an academic year.""")
    elif any(word.lower() in message for word in ['four wheeler license', 'driving licence', 'driving license', 'license']):
        print("""Evidence Required: Copy of the Driving Licence clearly showing the issue date. The licence must be obtained during the original programme duration.""")
        print("Knowvia: Four-wheeler driving licence")
        print("""Activity Points: 5 points (maximum 5)""")
        
    elif any(word.lower() in message for word in ['community service', 'volunteer service','community','volunteer']):
        print("""Evidence Required: Certificate from the NSS Programme Officer, Faculty Coordinator, or authorized officials of Government departments, Local Bodies, or NGOs. Special volunteer service during pandemics/natural disasters and relief operations is included.""")
        print("Knowvia: Community Service and Allied Activities")
        print("""Activity Points: Two days: 5 points. Up to one week: 10 points. Maximum 10 points.""")

    elif any(word.lower() in message for word in ['blood donation','blood','donation']):
        print("""Evidence Required: Certificate from a Government Blood Bank, Medical College Blood Bank, District Hospital Blood Bank, or a hospital licensed by the State Blood Transfusion Council.""")
        print("Knowvia: Blood donation")
        print("""Activity Points: 5 points per blood donation (maximum 10 points).""")
       
    elif any(word.lower() in message for word in ['thrive']):
        print("""Evidence Required: Participation in the Government's Tribal Higher Education and Interactive Venture for Excellence (THRIVE) project for a minimum of 5 days in a semester.""")
        print("Knowvia: THRIVE Project")
        print("""Activity Points: 10 points per semester (maximum 20 points).""")
         
    elif any(word.lower() in message for word in ['tree planting','tree','planting','sapling']):
        print("""Evidence Required: Tree geo-tagging certificate issued by the University NSS Cell.""")
        print("Knowvia: Tree planting")
        print("""Activity Points: 5 points.""")

    elif any(word.lower() in message for word in ['nss volunteership', 'nss volunteer','nss']):
        print("""Evidence Required: NSS Volunteer must successfully complete two years of volunteership as per the NSS Manual. Certificate issued by the University NSS Cell.""")    
        print("Knowvia: NSS volunteership")
        print("""Activity Points: 30 points.""")

    elif any(word.lower() in message for word in ['nss leadership camp']):
        print("""Evidence Required: 100-hour camp. Certificate issued by the University NSS Cell.""")
        print("Knowvia: University-level NSS leadership camps")
        print("""Activity Points: 20 points.""")

    elif any(word.lower() in message for word in ['nss festival','nss']):
        print("""Evidence Required: Competition must be organized by the State Government or State NSS Cell.""")
        print("Knowvia: Winners in State-level NSS festival / State NSS meet / NSS competitions")
        print("""Activity Points: 15 points (First or Second position).""")

    elif any(word.lower() in message for word in ['special service certificate']):
        print("""Evidence Required: Issued by the State Government, State NSS Cell, or NCC Directorate for exceptional NSS/NCC activities.""")
        print("Knowvia: Special Service Certificate / Appreciation")
        print("""Activity Points: 15 points.""")

    elif any(word.lower() in message for word in ['nss award']):
        print("""Evidence Required: Documentary proof of the award.""")
        print("Knowvia: State or National NSS/NCC awards")
        print("""Activity Points: State award: 15 points. National-level award: 25 points. Maximum 40 points.""")

    elif any(word.lower() in message for word in ['approved nss camp']):
        print("""Evidence Required: Certificate issued by the University/State NSS Cell or NCC Directorate.""")
        print("Knowvia: Approved National Camps / NIC / NYF / Pre-RDC")
        print("""Activity Points: 15 points.""")

    elif any(word.lower() in message for word in ['volunteer service']):
        print("""Evidence Required: Minimum 10 days (50 hours) in an official State programme or special project initiated by the State Government / State NSS-NCC Directorate.""")
        print("Knowvia: Ten-day minimum volunteer service")
        print("""Activity Points: 15 points.""")

    elif any(word.lower() in message for word in ['republic day camp']):
        print("""Evidence Required: Participation in Republic Day Camp (RDC), Independence Day Camp (IDC), or international events approved by the State Cell/Directorate of NSS/NCC.""")
        print("Knowvia: RDC / IDC / approved international NSS-NCC events")
        print("""Activity Points: 25 points.""")

    elif any(word.lower() in message for word in ['ncc certificate', 'ncc']):
        print("""Evidence Required: Certificate issued by the University / NCC Directorate.""")
        print("Knowvia: NCC Certificates")
        print("""Activity Points: NCC B Certificate: 20 points. NCC C Certificate: 30 points. One year NCC with minimum parade attendance: 10 points.""")

    elif any(word.lower() in message for word in ['first aid','cpr','fire and safety trainning']):
        print("""Evidence Required: Minimum half-day certified training conducted at college level by Government organizations, approved training agencies, Fire and Rescue Services, or registered hospitals. Certificates must be issued by an accepted organization; where unavailable, faculty coordinator/NSS Programme Officer certification may be accepted.""")
        print("Knowvia: Emergency Response, First Aid, CPR and Fire Safety Training")
        print("""Activity Points: 5 points per training programme.""")

    elif any(word.lower() in message for word in ['swimming']):
        print("""Evidence Required: Certificate from Panchayat/Municipality swimming instructors, Kerala State Sports Council coaches, registered swimming academies, or the institution's Physical Education Department based on a formally conducted proficiency test.""")
        print("Knowvia: Basic swimming proficiency")
        print("""Activity Points: 5 points (maximum 5 points).""")

    elif any(word.lower() in message for word in ['tech fest participation', 'techfest participation', 'technical fest participation']):
        print("Knowvia: Tech-Fest participation (organized or approved by KTU)")
        print("""Activity Points: College: \n2; Zonal: 5\n; State: 10\n; National: 20\n; International: 30 points.""")

    elif any(word.lower() in message for word in ['tech fest winners']):
        print("Knowvia: Tech-Fest winners (organized or approved by KTU)")
        print("""Activity Points: College: 5\n; Zonal: 10\n; State: 20\n; National: 40\n; International: 40 points.""")

    elif any(word.lower() in message for word in ['professional society participation', 'ieee event participation', 'iet event participation','ieee','iet','asme','sae']):
        print("""Evidence Required: Examples of societies: IEEE, IET, ASME and SAE.""")
        print("Knowvia: Technical competitions/events by professional societies - participation")
        print("""Activity Points: College: 2\n; Zonal: 5\n; State: 10\n; National: 15\n; International: 20 points.""")

    elif any(word.lower() in message for word in ['professional society winners', 'ieee event winner', 'iet event winner']):
        print("""Evidence Required: For winners (1st, 2nd or 3rd) in events organized by professional societies such as IEEE, IET, ASME and SAE.""")
        print("Knowvia: Technical competitions/events by professional societies - winners")
        print("""Activity Points: College: 3\n; Zonal: 7\n; State: 15\n; National: 25\n; International: 35 points.""")

    elif any(word.lower() in message for word in ['conference','webinar','seminar','workshop','sttp']):
        print("""Evidence Required: Must be conducted by IITs, IIITs, NITs, Central Universities, Institutions of National Importance, or institutes ranked within NIRF Top 100. Events conducted as part of fest activities are excluded.""")
        print("Knowvia: Full-time conferences, seminars, webinars, workshops and STTPs")
        print("""Activity Points: 5 points per event (maximum 15 points).""")

    elif any(word.lower() in message for word in ['poster presentation', 'poster']):
        print("""Evidence Required: Event organized/approved by KTU or conducted by IITs, IIITs, NITs, Central Universities, Institutions of National Importance, or NIRF Top 100 institutions.""")
        print("Knowvia: Poster presentation - participation")
        print("""Activity Points: 5 points per event.""")

    elif any(word.lower() in message for word in ['paper presentation participation', 'paper presentation']):
        print("""Evidence Required: Events organized by KTU or conducted by IITs, IIITs, NITs, Central Universities, Institutions of National Importance, or NIRF Top 100 institutions.""")
        print("Knowvia: Paper presentation - participation (recognized institutions)")
        print("""Activity Points: 10 points per event.""")

    elif any(word.lower() in message for word in ['paper presentation winners']):
        print("""Evidence Required: Events organized/approved by KTU or conducted by IITs, IIITs, NITs, Central Universities, Institutions of National Importance, or NIRF Top 100 institutions.""")
        print("Knowvia: Paper presentation - winners (recognized institutions)")
        print("""Activity Points: First prize: 20 points.\n Second or Third: 15 points. \nMaximum 40 points.""")

    elif any(word.lower() in message for word in ['ktu affiliated paper']):
        print("Knowvia: Paper presentation participation (KTU-affiliated institutions)")
        print("""Activity Points: 5 points per event.""")

    elif any(word.lower() in message for word in ['ktu affiliated paper winners']):
        print("Knowvia: Paper presentation winners (KTU-affiliated institutions)")
        print("""Activity Points: First prize: 10 points.\n Second or Third: 7 points.""")

    elif any(word.lower() in message for word in ['professional membership', 'ieee membership', 'iet membership']):
        print("""Evidence Required: Minimum membership period of 2 academic years. Examples: IEEE, IET, ASME, SAE, ACM, ASCE and ISA.""")
        print("Knowvia: Membership in Student Professional Societies")
        print("""Activity Points: Member: 5\n; Executive Committee Member: 10\n; Student Secretary/Chapter Lead/Chair: 15 points.\n Student event coordinator: 5 points per event. Maximum 15 points.""")

    elif any(word.lower() in message for word in ['college union','union']):
        print("Knowvia: College Union members")
        print("""Activity Points: Office Bearers: 20\n; Executive Committee Members (excluding Office Bearers): 15\n; University Union Office Bearers: 30\n; University Union Members (excluding Office Bearers): 25 points.\n Maximum 30 points.\n Student coordinator: 5 points per event.""")

    elif any(word.lower() in message for word in ['department association']):
        print("""Evidence Required: Certificate from the HOD.""")
        print("Knowvia: Department Student Association activities")
        print("""Activity Points: Executive Committee Members / Office Bearers: 5 points per academic year.\n Student coordinator: 5 points per event.\n Maximum 10 points.""")

    elif any(word.lower() in message for word in ['class representative', 'class rep', 'cr']):
        print("""Evidence Required: One Class Representative per class. Certificate from SFA.""")
        print("Knowvia: Class Representative")
        print("""Activity Points: 5 points per academic year (maximum 10 points).""")

    elif any(word.lower() in message for word in ['industrial visit coordinator','iv']):
        print("""Evidence Required: Minimum 6 days. Maximum 2 coordinators per class.""")
        print("Knowvia: Industrial Visit Coordinator")
        print("""Activity Points: 5 points (maximum 5 points).""")

    elif any(word.lower() in message for word in ['placement cell','placement']):
        print("""Evidence Required: Minimum one academic year. Maximum 2 coordinators; at least one must be a female student. Certificate from Staff-in-Charge of CGPU.""")
        print("Knowvia: Placement Cell")
        print("""Activity Points: Executive Committee Member: 5 points. Coordinator/Convenor: 10 points. Maximum 10 points.""")

    elif any(word.lower() in message for word in ['iedc']):
        print("""Evidence Required: Minimum one academic year. Certificate from Staff-in-Charge of IEDC Cell.""")
        print("Knowvia: IEDC Cell")
        print("""Activity Points: Executive Committee Member / Office Bearer: 5 points per academic year. \nStudent coordinator: 5 points per event. \nMaximum 10 points.""")

    elif any(word.lower() in message for word in ['yip group 2']):
        print("""Evidence Required: Minimum one academic year. Certificate from K-DISC or authorized YIP officials.""")
        print("Knowvia: Young Innovators Programme (K-DISC), Group II")
        print("""Activity Points: Student Coordinator: 5 points.\n Maximum 10 points.""")

    elif any(word.lower() in message for word in ['stride group 2','stride']):
        print("""Evidence Required: Minimum one academic year. Certificate from K-DISC or authorized STRIDE officials.""")
        print("Knowvia: STRIDE - Social Technology & Research for Inclusive Design Excellence")
        print("""Activity Points: Certified one-year volunteer: 5\n; STRIDE member: 5\n; Leadership Team role: 10\n; High Impact Project Team: L1 10, L2 15, L5 20 points.\n Maximum 20 points.""")

    elif any(word.lower() in message for word in ['magazine editorial board','editorial']):
        print("""Evidence Required: Certificate from the Editorial Committee staff-in-charge or College Union Advisor.""")
        print("Knowvia: College Magazine Editorial Board (other than Magazine Editor)")
        print("""Activity Points: 5 points. Maximum 10 points; awarded to a maximum of 8 students per academic year.""")

    elif any(word.lower() in message for word in ['hobby clubs','hobby','club']):
        print("""Examples: Photography, Film, Music, Dance, Literary, Debate, Coding and Nature Clubs.""")
        print("""Evidence Required: Certificate from Club staff-in-charge and College Union Advisor. Maximum 10 points.""")
        print("Knowvia: Hobby Clubs under College Union")
        print("""Activity Points: Executive Committee Members / Convenors: 5 points per academic year.""")

    elif any(word.lower() in message for word in ['foss']):
        print("""Evidence Required: Minimum club period: one academic year. Certificates from ICFOSS, ICFOSS-approved event organizers, or FOSS Club faculty-in-charge.""")
        print("Knowvia: ICFOSS / FOSS Club activities")
        print("""Activity Points: FOSS Club member (at least 2 activities): 5\n; Student Lead/Coordinator/Ambassador: 10\n; ICFOSS-approved workshop/bootcamp (minimum 2 days): 5\n; FOSS hackathon/event: 5\n; validated open-source contribution: 10\n; ICFOSS project development/internship (minimum 15 days): 10 points. Maximum 20 points.""")

    elif any(word.lower() in message for word in ['short term internship', 'internship']):
        print("""Evidence Required: Minimum 2 weeks or 10 working days. Certificate from the organization, company or institution.""")
        print("Knowvia: Short-Term Internship / Clinical Exposure Training")
        print("""Activity Points: 10 points (maximum 10 points).""")

    elif any(word.lower() in message for word in ['english proficiency', 'toefl', 'ielts', 'bec','proficiency']):
        print("""Evidence Required: Official score report/digital scorecard. Test must be taken during the original programme duration.""")
        print("Knowvia: English Proficiency Certifications")
        print("""Activity Points: TOEFL iBT: score 105 or above = 30; 95-104 = 25; 80-94 = 20. \nIELTS Academic: band 7.5 or above = 30; 7.0 = 25; 6.5 = 20. \nPTE Academic: 76 or above = 30; 65-75 = 25; 58-64 = 20. \nCambridge BEC: Higher (C1) = 25; Vantage (B2) = 20; Preliminary (B1) = 15.\n Maximum 30 points.""")

    elif any(word.lower() in message for word in ['aptitude proficiency', 'gre', 'gate', 'cat', 'gmat']):
        print("""Evidence Required: Official scorecard showing score, percentile, test date and candidate details.""")
        print("Knowvia:  Aptitude Proficiency Certifications")
        print("""Activity Points: GRE: 320 or above = 30; 310-319 = 25; 300-309 = 20.\nGATE: AIR within 5000 = 30; AIR 5001-15000 = 25; qualified valid score = 20. \nCAT: 95 percentile or above = 30; 90-94 = 25; 85-89 = 20. \nGMAT: 700 or above = 30; 650-699 = 25; 600-649 = 20. Maximum 30 points.""")

    elif any(word.lower() in message for word in ['industrial visit report','iv report']):
        print("""Evidence Required: Visit at least four industries relevant to the branch. Prepare a report with observations, processes studied, learning outcomes and photographs. Report must be certified by faculty coordinators/members who accompanied the visit and the SFA.""")
        print("Knowvia: Industrial Visit / Industrial Training Report (S5 or S6)")
        print("""Activity Points: 5 points.""")

    elif any(word.lower() in message for word in ['best project']):
        print("""Evidence Required: One selected student from each class. Minimum class strength: 30. Certificate from Project/Seminar Evaluation Committee Coordinator and SFA, approved by HoD.""")
        print("Knowvia: Best Mini Project / Best Project / Best Seminar")
        print("""Activity Points: 5 points.""")

    elif any(word.lower() in message for word in ['long term internship']):
        print("""Evidence Required: Minimum period of 3.5 months as per KTU Long-Term Internship Guidelines. Completion certificate must mention start and end dates.""")
        print("Knowvia: Long-Term Internship")
        print("""Activity Points: 15 points.""")

    elif any(word.lower() in message for word in ['leap']):
        print("""Evidence Required: Official LEAP certificate from IIT Madras Incubation Cell/certified training partners, or project completion letter from LEAP Mentor/IITMIC.""")
        print("Knowvia: LEAP - IIT Madras Incubation Cell Skill Development Bootcamps")
        print("""Activity Points: LEAP Bootcamps LPB01 and LPB02: 10 points. \nLEAP courses LP1XX/LP2XX/LP3XX: 15 points per course.\n LEAP project/prototype assigned by mentor: 20 points.\n Maximum 30 points.""")

    elif any(word.lower() in message for word in ['yip group 3','yip']):
        print("""Evidence Required: Certificate issued by K-DISC or authorized YIP officials.""")
        print("Knowvia: - Young Innovators Programme (K-DISC), Group III")
        print("""Activity Points: Idea accepted in YIP portal: 5;\n shortlisted for District Round: 10; \nDistrict-level Winner/Finalist: 20; \nState-level Winner: 35 points. \nMaximum 35 points.""")

    elif any(word.lower() in message for word in ['stride group 3']):
        print("""Evidence Required: Certificate issued by K-DISC or authorized STRIDE officials.""")
        print("Knowvia: STRIDE - Group III")
        print("""Activity Points: Phase 1 idea accepted: 5;\n selected to Phase 2 (Top 100+ teams): 10; \nselected to Phase 3 (Top 30+ teams / State finalists): 20;\n State-level Winner: 35 points. \nMaximum 35 points.""")

    elif any(word.lower() in message for word in ['gdc','ai workforce']):
        print("""Evidence Required: Certificate issued by AICTE, official programme executor or National Health Mission (NHM).""")
        print("Knowvia: GDC AI Workforce Internship Programme")
        print("""Activity Points: AI Grading Test completed: 5;\n Learning Track completed: 15;\n Fellowship Track coursework completed: 25;\n 6-month internship completed (GDC Fellow): 35 points. \nMaximum 35 points.""")

    elif any(word.lower() in message for word in ['icfoss solution','icfoss']):
        print("""Evidence Required: A working FOSS-based solution or innovation certified by ICFOSS. Certificate issued by ICFOSS.""")
        print("Knowvia: ICFOSS working FOSS-based solution or innovation")
        print("""Activity Points: 25 points.""")

    elif any(word.lower() in message for word in ['startup']):
        print("""Evidence Required: Registered under MSME, DPIIT, ROC, Kerala Startup Mission, or any recognized Government body.""")
        print("Knowvia: Start-up Company (Legally Registered)")
        print("""Activity Points: 30 points.""")

    elif any(word.lower() in message for word in ['patent']):
        print("""Evidence Required: Documentary evidence issued by the respective competent authority.""")
        print("Knowvia: Patent / Intellectual Property")
        print("""Activity Points: Patent application filed with IPO/WIPO: 20;\n published in Patent Journal: 30;\n legally granted/approved: 40;\n patent licensed to industry/user: 40 points.\n Maximum 40 points.""")

    elif any(word.lower() in message for word in ['prototype']):
        print("""Evidence Required: Develop a functional hardware/software working model, test basic performance and obtain validation from the Innovation Cell or approved Government agency. Submit prototype validation certificate/letter.""")
        print("Knowvia: Prototype Development and Testing")
        print("""Activity Points: 40 points.""")

    elif any(word.lower() in message for word in ['venture capital','venture','capital']):
        print("""Evidence Required: Funding agreement, sanction letter or investment confirmation issued by the angel investor or recognized funding body for a student-developed product/idea.""")
        print("Knowvia: Venture Capital / Angel Funding")
        print("""Activity Points: 40 points.""")

    elif any(word.lower() in message for word in ['societal innovation','innovation']):
        print("""Evidence Required: Student-developed solution addressing community needs, implemented through IEDC, local bodies or approved Government agencies. Validation letter must confirm implementation and measurable social impact.""")
        print("Knowvia: Societal Innovations")
        print("""Activity Points: 40 points.""")

    elif any(word.lower() in message for word in ['research publication', 'research paper', 'journal publication','research']):
        print("""Evidence Required: Paper copy or acceptance letter from the Editor/Editorial Office.""")
        print("Knowvia: Research Publication in Reputed Journals")
        print("""Activity Points: SCI/SCIE/Scopus Q1-Q2 journals: 40 points.\n SCI/SCIE/Scopus Q3-Q4 journals: 25 points.\n Maximum 40 points.""")

    elif any(word.lower() in message for word in ['national hackathon', 'hackathon']):
        print("""Evidence Required: Examples include Smart India Hackathon (SIH), KAVACH Cybersecurity Hackathon, and hackathons organized by Central Government departments/missions. Certificate from hackathon organizing authority.""")
        print("Knowvia: National Hackathons")
        print("""Activity Points: First prize: 40; \nSecond prize: 35; \nThird prize: 30 points. \nMaximum 40 points.""")

    elif any(word.lower() in message for word in ['international hackathon','hackathon']):
        print("""Evidence Required: Examples include NASA International Space Apps Challenge, Microsoft Imagine Cup, Google Solution Challenge, IBM Call for Code, Meta Global Hackathon, IEEE YESIST12 Global Finals, AWS Hackathons, Hack Zurich and Junction. Certificate from organizing authority.""")
        print("Knowvia: International Hackathons")
        print("""Activity Points: First prize: 40; \nSecond/Third prize: 35; \nParticipation: 30 points. \nMaximum 40 points.""")

    elif any(word.lower() in message for word in ['skilling course','nptel','swayam', 'skill course']):
        print("""Evidence Required: Only University-approved courses count. Certificates must be issued by the platform/organization. The SFA must verify that the course is on the University's approved list and its duration is stated. Approved SWAYAM/NPTEL and Spoken Tutorial courses may be included as notified by the University. Courses not approved and published by KTU do not receive points.""")
        print("Knowvia: Skilling Certificates (Approved by the University)")
        print("""Activity Points: 1 point per hour of approved skilling course completed. Maximum 40 points.""")

    else:
        print("Knowvia: Sorry, I could not find that activity.")



def chatbot_response(user_message):
    """Route each message to the correct Knowvia feature."""
    message = user_message.lower().strip()

    if not message:
        print("Knowvia: Please enter a message.")
        return

    # Greetings
    greetings = [
        "hi", "hello", "hey", "heyy", "heyyy", "hii", "hiii",
        "helo", "helloo", "hai", "yo", "howdy", "sup", "wassup",
        "good morning", "morning", "good afternoon", "afternoon",
        "good evening", "evening", "how are you", "hey there",
        "hello there", "hi there", "are you there", "hello bot"
    ]
    if any(word in message for word in greetings):
        print("Knowvia: Hello! Welcome to Knowvia. How can I help you?")
        print("Knowvia: You can ask for academic resources or KTU activity points.")
        return

    # Academic-resource section
    academic_words = [
        "academic", "academics", "physics", "math", "mathematics",
        "engineering graphics", "graphics", "bee", "electrical",
        "electronics", "atp", "algorithm", "programming",
        "module", "linear algebra", "differential equation", "laplace",
        "optics", "laser", "semiconductor"
    ]
    if any(word in message for word in academic_words):
        # If the user names a subject directly, open it without asking twice.
        if any(term in message for term in ("physics", "optics", "laser", "semiconductor")):
            physics()
        elif any(term in message for term in (
            "math", "linear algebra", "differential equation", "laplace"
        )):
            mathematics()
        elif any(term in message for term in ("engineering graphics", "graphics", " eg ")):
            EG()
        elif any(term in message for term in (
            "bee", "electrical", "electronics", "electronic"
        )):
            BEE()
        elif any(term in message for term in ("atp", "algorithm", "programming", "python")):
            ATP()
        else:
            print("Knowvia: Available academic subjects")
            print("1) Physics")
            print("2) Mathematics")
            print("3) Engineering Graphics (EG)")
            print("4) Basic Electrical and Electronics Engineering (BEE)")
            print("5) Algorithmic Thinking with Python (ATP)")
            choice = input("You: ").lower().strip()

            if choice in ("1", "physics"):
                physics()
            elif choice in ("2", "maths", "math", "mathematics"):
                mathematics()
            elif choice in ("3", "eg", "engineering graphics", "graphics"):
                EG()
            elif choice in ("4", "bee", "electrical", "electronics", "electronic"):
                BEE()
            elif choice in ("5", "atp", "algorithm", "python", "programming"):
                ATP()
            else:
                print("Knowvia: Invalid subject. Please try again.")
        return

    # Anything not recognized as an academic request is checked against
    # the KTU activity-points database.
    activity_response(user_message)


def run_chatbot():
    print("Hello! Welcome to Knowvia - KTU Academic Resources and Activity Points Chatbot")
    print("Ask about academic resources or KTU activity points.")
    print("Type 'bye' or 'exit' to close Knowvia.")

    while True:
        user_message = input("\\nYou: ").strip()
        if user_message.lower() in ("bye", "goodbye", "exit", "quit", "stop"):
            print("Knowvia: Thank you for connecting with Knowvia!")
            print("Knowvia: Keep learning and keep growing. Goodbye!")
            break
        chatbot_response(user_message)


if __name__ == "__main__":
    run_chatbot()
