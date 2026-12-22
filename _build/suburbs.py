# Copy for the eight suburb landing pages.
# Only verified facts: phone, ABN, the four services, 13+ years of cleaning
# experience, public liability insurance, police check, residential and
# commercial, local to the Liverpool and Fairfield area.
# No prices, times, addresses, hours, review counts or guarantees.
#
# Block types used in "blocks":
#   ("prose",   {"h2": ..., "paras": [...], "img": "couch" | "tile" | None})
#   ("reasons", {"h2": ..., "intro": ... (optional), "items": [(h3, text), ...]})

SUBURBS = [
    {
        "slug": "carpet-cleaning-liverpool",
        "name": "Liverpool",
        "postcode": "2170",
        "description": "Carpet and couch cleaning in Liverpool NSW. Rugs, tiles, grout and windows as well. 13+ years' experience, insured and police checked. Call 0414 612 749.",
        "lead": "Liverpool is home ground for E&J Carpet Cleaning. We clean carpets, rugs, couches, tiles and windows in houses, units, offices and shops across the suburb. Call or WhatsApp and we will give you a free quote.",
        "blocks": [
            ("prose", {
                "h2": "Carpet and rug cleaning",
                "paras": [
                    "Carpet cops more wear than anything else in a home. The hallway goes grey down the middle. Something gets spilt in the lounge room and never quite comes out. The dog picks a favourite corner and stays there. A deep clean deals with everyday traffic, stains and pet marks, and it lifts fibres that have gone flat and tired.",
                    "We clean rugs as well. When you call, tell us roughly how big the rug is and what it is made of, and we will tell you how we would go about it.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Couches and upholstery",
                "paras": [
                    "A couch gets used every single day and almost never gets cleaned. We clean fabric and leather lounges, armchairs, dining chairs and office seating. Leather and fabric are not treated the same way, so let us know which one you have.",
                    "It makes sense to book the couch with the carpet. A clean carpet shows up a grubby lounge straight away.",
                ],
                "img": "couch",
            }),
            ("reasons", {
                "h2": "Who we clean for in Liverpool",
                "items": [
                    ("Family homes", "Houses, townhouses and units. One room or the whole place. If you only want the lounge room and the stairs done, that is fine."),
                    ("Rentals and end of lease", "Moving out, or getting a property ready for the next tenant? We clean carpets for tenants, landlords and property managers. Tell us your move date when you call."),
                    ("Offices and shops", "Liverpool has a busy centre, and busy floors get dirty fast. We clean carpet, office chairs, tiled areas and front windows for local businesses."),
                ],
            }),
            ("prose", {
                "h2": "Tiles, grout and windows",
                "paras": [
                    "Tiles are easy to mop. Grout is not. The lines go dark over time because dirt settles into them and a mop only moves it around. We clean tiles and grout in kitchens, bathrooms, entries and shop floors, and lift the built-up grime out of the lines. If you are not sure whether your tiles are worth doing, send us a photo of the grout.",
                    "We also clean windows. Streak-free glass for homes, and for shopfronts that need to look sharp from the street. Ask for windows when you book the carpet and we will quote both.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Why Liverpool locals call E&J",
                "paras": [
                    "We have more than 13 years of cleaning experience behind us. We carry public liability insurance and we are police checked, which matters when you are letting someone into your home or your business. We work in homes and in businesses. Our ABN is 58 929 678 649.",
                    "We are local to the Liverpool and Fairfield area, so Liverpool is not a long drive for us. Ring 0414 612 749 and tell us what needs cleaning, or send a WhatsApp with your suburb and a photo. We will come back to you with a quote.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("How soon can you get to Liverpool?", "It depends on what is already booked that week. Call or WhatsApp 0414 612 749 and we will tell you the next time we can be there."),
            ("How long does the carpet take to dry?", "It varies with the carpet, how much cleaning it needed and the weather on the day. We will give you a straight answer for your job when we quote. Leaving windows open helps it along."),
            ("Do you do end of lease carpet cleaning in Liverpool?", "Yes. We clean carpets for tenants moving out and for landlords and agents between tenancies. Let us know your handover date so we can book around it."),
            ("Do you clean couches as well?", "Yes, fabric and leather. You can book a couch on its own or together with the carpet."),
        ],
        "nearby": ["carpet-cleaning-casula", "carpet-cleaning-moorebank", "carpet-cleaning-prestons", "carpet-cleaning-cabramatta"],
    },
    {
        "slug": "carpet-cleaning-fairfield",
        "name": "Fairfield",
        "postcode": "2165",
        "description": "Carpet cleaning in Fairfield NSW for units, houses and shops. Couch, tile, grout and window cleaning too. Insured and police checked. Call 0414 612 749.",
        "lead": "Carpet, couch, tile and window cleaning for Fairfield homes and businesses. We are local, we have more than 13 years of cleaning experience, and a quote costs you nothing. Call or send a WhatsApp.",
        "blocks": [
            ("prose", {
                "h2": "Units, townhouses and houses",
                "paras": [
                    "Fairfield has a real mix. Houses, townhouses, blocks of units and some newer apartment buildings. We clean in all of them. If you are in a unit, tell us which floor you are on and whether there is a lift, so we know what we are walking into.",
                    "Smaller places show dirt faster. One lounge room does the job of three, and the carpet in it wears to match. A deep clean goes after the traffic areas and the stains you have stopped noticing.",
                ],
                "img": None,
            }),
            ("reasons", {
                "h2": "What we clean",
                "intro": "Four services. Book one, or have a few done together.",
                "items": [
                    ("Carpet and rugs", "Deep cleaning for everyday traffic, spills, pet marks and carpet that looks flat and tired. Rugs too."),
                    ("Couches and chairs", "Fabric and leather lounges, armchairs and dining chairs. Office seating as well, if you run a business in Fairfield."),
                    ("Tiles and grout", "Kitchen, bathroom and entry tiles. We lift the built-up grime out of the grout lines, which is the part a mop cannot reach."),
                    ("Windows", "Clear, streak-free glass for homes and shopfronts."),
                ],
            }),
            ("prose", {
                "h2": "Moving out of a rental?",
                "paras": [
                    "If you rent in Fairfield, sooner or later you will be handing keys back. We clean carpets for tenants on the way out, and for landlords and agents getting a place ready for whoever is next. Check your lease for what it asks for and tell us when you call. Give us as much notice as you can before the handover date. We cannot speak for your agent, but we can make sure the carpet has been cleaned properly.",
                    "Couches come up in rentals too. If the place is furnished, or you are taking the lounge with you and want it fresh for the new house, we can do it on the same booking.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Shops and offices",
                "paras": [
                    "Fairfield is a working town centre as much as a place to live. Carpet near a shop door takes the worst of the foot traffic, and tiled floors go dull as the grout darkens. We clean carpet, tiles, grout, office chairs and front windows for local businesses. Tell us what times suit you and we will work out a booking.",
                    "Office chairs are easy to forget. They get sat in all day and rarely get cleaned, and we do fabric and leather ones.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Who you are dealing with",
                "paras": [
                    "E&J Carpet Cleaning is a local business covering the Liverpool and Fairfield area. We have 13+ years of cleaning experience. We hold public liability insurance and a police check, and we work for households and businesses. ABN 58 929 678 649.",
                    "The quickest way to get a price is to call 0414 612 749. If you would rather type, WhatsApp us your suburb, what needs cleaning and roughly how many rooms.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("When is the earliest you can come out to Fairfield?", "That comes down to our bookings for the week. Call or WhatsApp and we will tell you the first day we have free."),
            ("How long before we can walk on the carpet?", "Drying time changes with the type of carpet, how deep the clean was and how much air is moving through the place. A unit with few windows can take longer. Ask us when you book and we will tell you what to expect."),
            ("Do you clean carpets for end of lease in Fairfield?", "Yes, for tenants, landlords and property managers. Tell us what your lease or agent has asked for and when the keys go back."),
            ("Can you clean my couch too?", "Yes. We clean fabric and leather couches, and you can add one to a carpet booking."),
        ],
        "nearby": ["carpet-cleaning-cabramatta", "carpet-cleaning-bonnyrigg", "carpet-cleaning-liverpool"],
    },
    {
        "slug": "carpet-cleaning-cabramatta",
        "name": "Cabramatta",
        "postcode": "2166",
        "description": "Carpet, couch and tile cleaning in Cabramatta for shops, offices and homes. 13+ years' experience, insured, police checked. Call 0414 612 749 for a quote.",
        "lead": "E&J Carpet Cleaning works in Cabramatta for shop owners, offices and households. Carpets, rugs, couches, tiles, grout and windows. We are insured, police checked and close by. Call or WhatsApp for a free quote.",
        "blocks": [
            ("prose", {
                "h2": "Shops, offices and places to eat",
                "paras": [
                    "Cabramatta is known for its shops and its food, and busy floors get dirty fast. We clean for local businesses. That means carpet in offices and waiting rooms, chairs and bench seating, tiled floors and the grout between them, and front windows.",
                    "Grout is usually the first thing to give a place away. Tiles wipe clean, but the lines between them hold on to grime and go dark. We lift that build-up out so the floor looks even again.",
                    "Tell us your trading hours when you call and we will look for a time that works for both of us.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Carpet cleaning at home",
                "paras": [
                    "At home it is the same story on a smaller scale. The path from the front door to the kitchen. The patch in front of the lounge. The kids' rooms. We deep clean carpet to deal with traffic marks, stains and pet marks. Rugs too. Tell us the size and what they are made of when you call.",
                    "Big households are hard on carpet. If there are a lot of people under your roof, it is worth cleaning the main walkways more often than the rest.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Couches, dining chairs and office seating",
                "paras": [
                    "We clean fabric and leather. Lounges, armchairs, dining chairs, office chairs. Food and drink marks are the usual problem on a dining chair, and body oils are the usual problem on a couch arm. Tell us the fabric if you know it. If you do not, send a photo on WhatsApp.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Renting or managing a property",
                "paras": [
                    "We clean carpets at the end of a lease. That can be for the tenant moving out, or for the landlord or agent before the next person moves in. Let us know the handover date and what the lease asks for.",
                    "Tenants come and go, and each one leaves a bit more wear behind. A deep clean between tenancies deals with the traffic marks and stains before the next person moves in.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Windows",
                "paras": [
                    "Clean glass matters more on a shopfront than anywhere, because it is the first thing a customer sees. We clean windows for businesses and for homes, and we leave them streak-free. If you are booking the floors for a shop, ask us to quote the front glass at the same time.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Why us",
                "paras": [
                    "E&J Carpet Cleaning has 13+ years of cleaning experience. We have public liability insurance and a police check. We are local to the Liverpool and Fairfield area, which puts Cabramatta on our doorstep. We work for households and for businesses. ABN 58 929 678 649.",
                    "Call 0414 612 749 for a quote, or WhatsApp us with what you need cleaned.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("How quickly can you get to Cabramatta?", "Call or WhatsApp us and we will check the diary. How soon depends on the jobs already booked, so the earlier you get in touch the better."),
            ("How long will the carpet be wet?", "There is no single answer. It depends on the carpet, the weather and how heavily soiled it was. For a shop, tell us when you need the floor back in use and we will plan around that."),
            ("Do you do end of lease cleaning in Cabramatta?", "Yes, we clean carpets at the end of a lease for tenants, landlords and agents."),
            ("Do you clean couches and chairs too?", "Yes. Fabric and leather couches, plus dining chairs and office chairs."),
        ],
        "nearby": ["carpet-cleaning-fairfield", "carpet-cleaning-bonnyrigg", "carpet-cleaning-liverpool", "carpet-cleaning-green-valley"],
    },
    {
        "slug": "carpet-cleaning-green-valley",
        "name": "Green Valley",
        "postcode": "2168",
        "description": "Carpet cleaning in Green Valley for family homes. Couch cleaning, tiles, grout and windows too. Insured and police checked. Call 0414 612 749 for a quote.",
        "lead": "Green Valley is a suburb of family homes, and family homes are hard on carpet. E&J Carpet Cleaning deep cleans carpets, rugs, couches and tiled floors, and cleans windows too. Call or WhatsApp us for a free quote.",
        "blocks": [
            ("prose", {
                "h2": "Kids, pets and carpet",
                "paras": [
                    "If you have children or a dog, you already know where the carpet is worst. Outside the bedrooms. In front of the TV. Wherever the dog sleeps. Juice, mud, texta and the odd accident all end up in the pile.",
                    "We deep clean carpet for exactly that kind of wear. Everyday traffic, stains and pet marks. Some marks come out completely and some only fade, depending on what they are and how long they have been there. Tell us what caused the stain if you know. It helps.",
                    "Got rugs in the lounge or the kids' rooms? We clean those as well.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "The family couch",
                "paras": [
                    "The lounge is where everyone eats, naps and watches the footy, so it picks up everything. We clean fabric and leather couches, recliners and armchairs. If you are booking the carpet anyway, add the couch. One visit, both done.",
                    "Leather needs different care to fabric, so tell us what the couch is made of. If you are not sure, a photo on WhatsApp will do.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Tiled floors and grout",
                "paras": [
                    "Plenty of homes have tiles through the kitchen, the bathrooms and the living area. The tiles themselves stay fairly clean. The grout does not. It darkens a little every year, until one day you notice it is a different colour to when you moved in. We clean tiles and grout and lift out the grime that mopping leaves behind. Tell us roughly how big the tiled area is, or which rooms, and we will include it in the quote.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Windows",
                "paras": [
                    "Finger marks, dust and rain spots. They are easy to forget until the sun comes through in the afternoon and shows every mark. We clean windows and leave the glass clear and streak-free. Ask about windows when you call for your carpet quote.",
                ],
                "img": None,
            }),
            ("reasons", {
                "h2": "Not only family homes",
                "items": [
                    ("Rentals and end of lease", "Tenants moving out, and landlords or agents preparing a house for the next family. Tell us the date the keys are due back."),
                    ("Offices and shops", "Local businesses in and around Green Valley. Carpet, chairs, tiled floors and windows."),
                    ("One room or the whole house", "You do not need to book every room. If it is only the lounge and the hallway that need it, that is all we will quote."),
                ],
            }),
            ("prose", {
                "h2": "Who is coming to your house",
                "paras": [
                    "It is fair to ask who you are letting in. E&J Carpet Cleaning has more than 13 years of cleaning experience. We hold public liability insurance and a police check. We are local to the Liverpool and Fairfield area, and Green Valley is part of our patch. Our ABN is 58 929 678 649.",
                    "Call 0414 612 749, or WhatsApp us with your suburb and what needs doing.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("How soon can you come to Green Valley?", "Ring or WhatsApp and we will tell you our next opening. It changes week to week with how many jobs are booked."),
            ("When can the kids go back on the carpet?", "Once it is dry. How long that takes depends on the carpet, the weather and how much airflow the room gets, so we will tell you on the day rather than guess here. Fans and open windows speed it up."),
            ("Do you do end of lease carpet cleans in Green Valley?", "Yes. We do them for tenants, and for owners and agents."),
            ("Can you do the couch while you are here?", "Yes. We clean fabric and leather couches. Mention it when you book so we allow time for it."),
        ],
        "nearby": ["carpet-cleaning-bonnyrigg", "carpet-cleaning-prestons", "carpet-cleaning-liverpool", "carpet-cleaning-cabramatta"],
    },
    {
        "slug": "carpet-cleaning-bonnyrigg",
        "name": "Bonnyrigg",
        "postcode": "2177",
        "description": "Carpet and couch cleaning in Bonnyrigg NSW, with tiles, grout and windows on the same booking. Local, insured and police checked. Call 0414 612 749.",
        "lead": "Need more than the carpet done? In Bonnyrigg we clean carpets, rugs, couches, tiles, grout and windows, and you can book them together. E&J Carpet Cleaning is local, insured and police checked. Call or WhatsApp for a quote.",
        "blocks": [
            ("prose", {
                "h2": "Book one job or a few",
                "paras": [
                    "Some people want a single bedroom done. Others want the whole house gone over before guests arrive. Either is fine. Our quote form has an option for multiple services, so you can ask for the carpets, the lounge and the bathroom tiles in one go and we will quote the lot.",
                    "It helps to walk through the house before you call. Note which rooms have carpet, how many couches there are, and where the tiles are. The more we know, the closer the quote.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Carpet and rugs",
                "paras": [
                    "Carpet does not get dirty evenly. The doorways, the hallway and the strip in front of the couch wear first, and the rest follows. We deep clean the carpet to deal with that traffic wear, along with stains, pet marks and fibres that have gone dull.",
                    "Rugs can be cleaned too. Let us know what you have, how big it is and what it is made of.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Fabric and leather couches",
                "paras": [
                    "Couches hide dirt well, right up until you clean one cushion and see the difference. We clean fabric lounges and leather ones, as well as armchairs and dining chairs. Each material needs its own approach, so tell us what yours is made of or send us a photo.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Tile and grout cleaning",
                "paras": [
                    "If your grout used to be a lighter colour, it probably still is underneath. Mopping spreads dirty water into the lines and it dries there. Scrubbing it out by hand with a brush is slow work, which is why most people give up halfway across the kitchen. We clean the tiles and get the build-up out of the grout in kitchens, bathrooms, laundries and living areas.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Window cleaning",
                "paras": [
                    "Clean windows change how a room feels, and they are the job most people put off. We clean them streak-free for homes and for business fronts. Tell us roughly how many windows there are, and whether it is a house or a shop.",
                ],
                "img": None,
            }),
            ("reasons", {
                "h2": "Who we work for in Bonnyrigg",
                "items": [
                    ("Home owners", "Family homes of every size, from a couple of rooms to every floor in the house."),
                    ("Tenants, landlords and agents", "Carpet cleaning at the end of a lease or between tenants. Tell us what the lease requires and when you hand over."),
                    ("Local businesses", "Offices, shops and shared spaces that need carpet, seating, tiles or windows cleaned."),
                ],
            }),
            ("prose", {
                "h2": "A bit about us",
                "paras": [
                    "E&J Carpet Cleaning has 13+ years of cleaning experience. We are covered by public liability insurance, we are police checked, and we are local to the Liverpool and Fairfield area, so Bonnyrigg is close to home. We do residential and commercial cleaning. ABN 58 929 678 649.",
                    "Phone 0414 612 749, or WhatsApp us what you need cleaned. Ask us anything before you book.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("How far ahead do I need to book in Bonnyrigg?", "It depends on the week. Sometimes we can fit a job in quickly and sometimes the diary is full for a while. Call or WhatsApp and we will give you the next available time."),
            ("How long does carpet take to dry after cleaning?", "It varies from job to job. Thicker carpet and humid days take longer, and good airflow shortens it. We will tell you what to expect once we have seen the carpet."),
            ("Do you clean carpets at the end of a lease?", "Yes, in Bonnyrigg and the suburbs around it, for tenants, landlords and agents."),
            ("Do you do couches as well as carpet?", "Yes. Fabric and leather. You can book both together and we will quote them as one job."),
        ],
        "nearby": ["carpet-cleaning-green-valley", "carpet-cleaning-cabramatta", "carpet-cleaning-fairfield"],
    },
    {
        "slug": "carpet-cleaning-moorebank",
        "name": "Moorebank",
        "postcode": "2170",
        "description": "Carpet cleaning in Moorebank for homes, rentals and offices. Couch, tile, grout and window cleaning too. Local and insured. Call 0414 612 749 for a quote.",
        "lead": "E&J Carpet Cleaning covers Moorebank for carpet, rug, couch, tile, grout and window cleaning. We work in homes, rentals, offices and shops, and we are local to the area. Call or WhatsApp for a free quote.",
        "blocks": [
            ("prose", {
                "h2": "Local, insured and police checked",
                "paras": [
                    "Start with who we are. E&J Carpet Cleaning is local to the Liverpool and Fairfield area. We have 13+ years of cleaning experience, public liability insurance and a police check. We do residential and commercial work, and our ABN is 58 929 678 649.",
                    "That is the short version. If you want to know anything else before you book, ring 0414 612 749 and ask.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Carpet cleaning for Moorebank homes",
                "paras": [
                    "In a house, carpet wears in lines. Front door to kitchen. Bedroom to bathroom. Up and down the stairs. Those lines are where a deep clean makes the most difference. We clean the full room, work on stains and pet marks, and lift pile that has been walked flat.",
                    "You can book one room or every room. If you are not sure how much needs doing, start with the areas that get walked on most and tell us about those.",
                    "Mention any rugs when you call and we will include them in the quote.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Lounges and chairs",
                "paras": [
                    "Fabric or leather, we clean both. That covers couches, armchairs and dining chairs at home, and chairs and reception seating at work. A couch that looks grey on the arms and headrests is carrying years of use, and that is the part a clean is aimed at.",
                    "Leather and fabric are cleaned differently. Tell us which you have, and how many seats, when you ask for a quote.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Offices, showrooms and shops",
                "paras": [
                    "Moorebank has a business and industrial side as well as its housing. If you run an office, a showroom or a shop there, we can clean the carpet, the chairs, the tiled areas and the front glass. Kitchenettes and bathrooms are where grout goes dark first, and we clean tile and grout to lift that grime out.",
                    "Carpet in an office wears the same way it does at home. The walkways between desks and the area around the door go first.",
                    "Tell us when the place is quiet and we will try to book around your day.",
                ],
                "img": "tile",
            }),
            ("reasons", {
                "h2": "Renting, selling or moving",
                "intro": "A move is when most people look hard at their floors. We can help at either end of it.",
                "items": [
                    ("End of lease", "We clean carpets for tenants handing a place back, and for landlords and agents between tenancies. Have your handover date ready when you call."),
                    ("Getting a house ready", "Fresh carpet and clean windows help a house show well. If you are preparing a place, tell us the date you are working to. We can do the carpet, the tiles and the windows together."),
                    ("Windows", "Streak-free window cleaning for homes and business fronts. Ask for it with your carpet quote, or book it on its own."),
                ],
            }),
        ],
        "faq": [
            ("How fast can you get to Moorebank?", "We are local, so travel is not the issue. It comes down to what is booked. Call or WhatsApp and we will tell you the soonest we can do."),
            ("How long until the carpet is dry?", "We cannot give one number that fits every job. Carpet type, weather and ventilation all change it. We will give you a realistic idea when we see the job."),
            ("Do you do end of lease cleans in Moorebank?", "Yes. Carpet cleaning for tenants moving out, and for owners and agents."),
            ("Do you clean couches too?", "Yes, fabric and leather couches, at home or in an office."),
        ],
        "nearby": ["carpet-cleaning-liverpool", "carpet-cleaning-casula", "carpet-cleaning-prestons"],
    },
    {
        "slug": "carpet-cleaning-prestons",
        "name": "Prestons",
        "postcode": "2170",
        "description": "End of lease and household carpet cleaning in Prestons NSW. Couch cleaning, tiles and windows too. Insured, police checked. Call 0414 612 749 for a quote.",
        "lead": "Moving out, moving in, or just sick of looking at the carpet? E&J Carpet Cleaning works in Prestons on carpets, rugs, couches, tiles and windows, for homes, rentals and businesses. Call or WhatsApp for a free quote.",
        "blocks": [
            ("prose", {
                "h2": "End of lease carpet cleaning",
                "paras": [
                    "If you are handing back a rental, the carpet is one of the first things that gets looked at. We clean carpets for tenants who are moving out. We also clean for landlords and property managers who need a place ready for the next tenant. Either way the job is the same.",
                    "Two things help us help you. First, read what your lease says about carpet cleaning and pass that on. Second, call early. The last few days before a handover are always busy, and we would rather book you in properly than squeeze you in.",
                    "We cannot tell you what an agent will decide. What we can do is clean the carpet properly.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Family homes",
                "paras": [
                    "Not moving anywhere? Most carpet just needs a proper clean now and then. We deal with the grey walkways, the old spills and the pet marks, and we clean rugs. You can book the whole house or only the rooms that bother you.",
                    "Rugs, stairs and hallways can all go on the same quote. Tell us how many rooms there are and whether there are stairs.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Couch and upholstery cleaning",
                "paras": [
                    "We clean fabric couches and leather couches, armchairs, dining chairs and office chairs. If you are moving, it is a good time to do the lounge. It is easier to clean before it goes on the truck than after it has been set up in the new place. Tell us whether it is fabric or leather when you call.",
                ],
                "img": "couch",
            }),
            ("prose", {
                "h2": "Tiles, grout and windows",
                "paras": [
                    "Bathrooms and kitchens are where a rental inspection or a house-proud owner looks next. We clean tiles and grout and lift out the built-up grime that makes a floor look older than it is. Grout is the slow part of any clean, and it is the part that makes the biggest visible change.",
                    "Windows finish the job. We clean them streak-free, for homes and for shop and office fronts.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Offices and shops in Prestons",
                "paras": [
                    "Work boots and office carpet do not mix well. Prestons has a big industrial and business area, and if your office is part of it, we can clean the carpet, the chairs, the tiled kitchen and bathrooms, and the front windows. The same goes for shops and showrooms. Let us know what hours you keep and we will work out a time.",
                ],
                "img": None,
            }),
            ("reasons", {
                "h2": "Why E&J",
                "intro": "Call 0414 612 749 or WhatsApp us, and ask anything you like before you book.",
                "items": [
                    ("13+ years of experience", "More than 13 years of cleaning experience across homes and businesses."),
                    ("Insured and police checked", "Public liability insurance and a police check. ABN 58 929 678 649."),
                    ("Local", "We are local to the Liverpool and Fairfield area. Prestons is close to home."),
                ],
            }),
        ],
        "faq": [
            ("How quickly can you come to Prestons?", "Sometimes soon, sometimes not, depending on bookings. Call or WhatsApp with the date you need and we will tell you straight whether we can make it."),
            ("How long will the carpet take to dry before I hand back the keys?", "Allow for drying when you pick your date. How long depends on the carpet and the weather, and an empty house with the windows shut dries slower. We will tell you what to allow when you book."),
            ("Do you do end of lease carpet cleaning in Prestons?", "Yes. For tenants, landlords and property managers. Tell us what your lease asks for."),
            ("Do you clean couches too?", "Yes. Fabric and leather couches, plus armchairs and dining chairs."),
        ],
        "nearby": ["carpet-cleaning-casula", "carpet-cleaning-liverpool", "carpet-cleaning-green-valley", "carpet-cleaning-moorebank"],
    },
    {
        "slug": "carpet-cleaning-casula",
        "name": "Casula",
        "postcode": "2170",
        "description": "Carpet and couch cleaning in Casula NSW. Tired carpet, rugs, tiles, grout and windows. 13+ years' experience, insured, police checked. Call 0414 612 749.",
        "lead": "Carpet that looks worn out is often just dirty. E&J Carpet Cleaning deep cleans carpets and rugs in Casula, and cleans couches, tiles, grout and windows as well. Call or WhatsApp us for a free quote.",
        "blocks": [
            ("prose", {
                "h2": "Before you replace it, get it cleaned",
                "paras": [
                    "Plenty of people decide their carpet is finished when what it really needs is a deep clean. Dirt sits low in the pile where a vacuum does not reach. It dulls the colour and flattens the fibres, and that is what makes carpet look old. We clean out that dirt, work on stains and pet marks, and bring tired-looking fibres back up.",
                    "A clean will not fix carpet that is worn through or coming apart. If that is what you have, we will say so.",
                    "Rugs are the same. Send us a photo and the rough size, and tell us what it is made of if you know.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Couch cleaning in Casula",
                "paras": [
                    "The same goes for the lounge. A fabric couch goes dull so slowly that nobody notices, and leather picks up a film from hands and hair. We clean both fabric and leather, including armchairs and dining chairs. Tell us which you have when you ring.",
                    "It is worth doing the couch on the same visit as the carpet. Fresh carpet under a tired lounge only makes the lounge look worse.",
                ],
                "img": "couch",
            }),
            ("reasons", {
                "h2": "Homes, rentals and workplaces",
                "items": [
                    ("Family homes", "Lounge rooms, hallways, stairs and bedrooms. Book a single room or the full house."),
                    ("Rentals and end of lease", "Handing back the keys, or getting a property ready to let? We clean carpets for tenants, owners and agents. Let us know the date you are working to."),
                    ("Offices and shops", "Carpet, office chairs, tiled floors and front windows for local businesses. Tell us when suits and we will sort out a time."),
                ],
            }),
            ("prose", {
                "h2": "Tile and grout",
                "paras": [
                    "Tiled floors have the same problem as carpet, only it shows in the lines. Grout is rough and slightly porous, so it holds dirt that a mop slides straight over. We clean tiles and grout in kitchens, bathrooms and living areas, and lift that built-up grime out. If you rent, grout is worth a look before your final inspection as well.",
                ],
                "img": "tile",
            }),
            ("prose", {
                "h2": "Window cleaning",
                "paras": [
                    "Once the floors are done, dirty glass stands out. We clean windows for homes and business fronts and leave them streak-free. You can ask for windows on their own or add them to another job. Tell us whether it is a house or a shopfront and roughly how many windows there are.",
                ],
                "img": None,
            }),
            ("prose", {
                "h2": "Why call E&J",
                "paras": [
                    "We have more than 13 years of cleaning experience. We carry public liability insurance and we are police checked. We do homes and businesses, and we are local to the Liverpool and Fairfield area, so Casula is nearby. Our ABN is 58 929 678 649.",
                    "Call 0414 612 749. Or WhatsApp us a photo of what needs cleaning and we will take it from there.",
                ],
                "img": None,
            }),
        ],
        "faq": [
            ("How soon can you come out to Casula?", "Casula is close for us, so it mostly depends on the diary. Call or WhatsApp and we will tell you the next time we have."),
            ("How long does carpet stay damp after a clean?", "That depends on the pile, the weather and how much air gets through the house. We would rather tell you on the day than promise a number here. Keeping windows open or a fan running helps."),
            ("Do you do end of lease carpet cleaning in Casula?", "Yes. We clean for tenants, owners and agents. Give us the handover date when you call."),
            ("Do you clean couches too?", "Yes, both fabric and leather."),
        ],
        "nearby": ["carpet-cleaning-liverpool", "carpet-cleaning-prestons", "carpet-cleaning-moorebank"],
    },
]
