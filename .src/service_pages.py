# Detail content for each individual service page.
# key = service name exactly as in CLEAN / HANDY in build.py
# photo = key in PHOTOS (build.py), extra photos added there.
DETAIL = {
    # ---------------- Pressure Cleaning ----------------
    "Driveways and concrete": dict(
        photo="hero",
        lead="Oil stains, tyre marks, mould and years of built-up grime lifted from your driveway, paths and concrete slabs.",
        about="Concrete holds onto dirt, and in the Redlands humidity it can turn dark and slippery in a few seasons. A proper pressure clean brings the surface back to an even, lighter finish and makes it safer underfoot. We clean edge to edge, rinse the mess away from your gardens and leave the area tidy.",
        incl=["Driveways and crossovers", "Paths, side passages and entries", "Garage floors and carports", "Concrete slabs, pads and bin areas", "Oil and tyre mark treatment", "Rinse down of nearby walls and edges"],
        note="Some old oil and rust stains can be lightened but not fully removed. We will tell you up front what to expect when we quote. We do not seal concrete."),
    "Pavers and outdoor areas": dict(
        photo="pavers",
        lead="Patios, pool surrounds, entertaining areas and steps cleaned back so you can enjoy them again.",
        about="Outdoor areas take the worst of the weather, and pavers and tiles quickly collect mould, moss and dirt in the joints. We clean the surface and joints, take care around pool edges, plants and furniture, and leave the area ready to use.",
        incl=["Paved patios and courtyards", "Pool surrounds and coping", "Outdoor tiles and alfresco areas", "Steps, stairs and landings", "Retaining wall faces", "Moss and mould in joints"],
        note="We do not re-sand or seal pavers. If your pavers need re-sanding after cleaning, we will let you know when we quote."),
    "Black stain and mould removal": dict(
        photo="clean",
        lead="Treatment for the black spotting, mould and mildew that comes with Queensland humidity.",
        about="Black spots on concrete, render and paths are usually mould or lichen, and pressure alone often will not shift them. We treat the affected areas and then clean them off, so the surface looks even again and the growth is slower to come back.",
        incl=["Black spotting on concrete and paths", "Mould on render, walls and fences", "Mildew on eaves and shaded areas", "Green growth on paths and steps", "Treatment and rinse of affected areas"],
        note="Mould will return over time in shaded and damp spots. We can talk you through how often an area is likely to need doing when we quote."),
    "House soft washing": dict(
        photo="homeowners",
        lead="A low-pressure wash for render, cladding, brick and eaves that cleans without damaging the surface.",
        about="Walls and eaves should not be blasted at high pressure. Soft washing uses low pressure and the right cleaning solution to lift dirt, cobwebs, mould and grime from the outside of your home, safely. It is one of the quickest ways to make a house look cared for.",
        incl=["Rendered and painted walls", "Weatherboard and cladding", "Brick and block walls", "Eaves, soffits and fascias", "Cobweb and spider removal", "Garage doors and entry areas"],
        note="We do not clean roofs. Soft washing covers the walls, eaves and outside surfaces of the house."),
    "Gutters and pergolas": dict(
        photo="decks",
        lead="Gutter faces, fascias, pergolas and patio roofs cleaned of dirt, black streaks and mould.",
        about="The outside face of a gutter picks up black streaks that make a whole house look tired. We clean gutter faces and fascias, and wash down pergolas and patio covers so the outdoor area looks fresh again.",
        incl=["Gutter faces and black streaks", "Fascias and barge boards", "Pergolas and timber beams", "Patio roofs and covers", "Shade structures and posts"],
        note="Gutter repairs are handled by our handyman side, so we can fix and clean in the same visit. We do not clean roofs."),
    "Exterior windows": dict(
        photo="real-estate-agents",
        lead="Outside glass, frames and tracks cleaned so your windows let the light back in.",
        about="Salt air, dust and rain spots build up on windows quickly near the bay. We clean the outside glass, wipe down frames and clear the tracks, leaving a streak-free finish.",
        incl=["Outside glass on single-storey homes", "Window frames and sills", "Sliding door glass and tracks", "Fly screen wash down", "Balustrade glass"],
        note="We clean the outside of windows only. We do not offer interior window cleaning."),
    "Pre-sale property package": dict(
        photo="real-estate-agents",
        lead="The outside of a home made ready for photos and open homes, in one booking.",
        about="First impressions sell homes. This package covers the outside clean-up that buyers notice first: the driveway, paths, walls and entry. Add the handyman touch-ups at the same time and the property is ready for the photographer in one visit.",
        incl=["Driveway, paths and entry clean", "House soft wash", "Black stain and mould treatment", "Exterior windows", "Patio and outdoor area clean", "Optional handyman touch-ups"],
        note="Tell us your photo or open home date when you ask for a quote and we will work back from it."),
    "Commercial and body corporate": dict(
        photo="commercial",
        lead="Shopfronts, car parks, common areas and unit complexes kept clean and presentable.",
        about="A clean entry tells customers and residents the place is looked after. We clean shopfronts, footpaths, car parks and common areas, and can work around your trading hours or residents. Fixed written quotes make it simple for managers and committees to approve.",
        incl=["Shopfronts, entries and footpaths", "Car parks and driveways", "Common-area paths and stairs", "Building soft washing", "Bin areas and loading docks", "Black stain and mould removal"],
        note="We can quote one-off cleans or regular visits. Ask about combining cleaning with handyman upkeep for common areas."),

    # ---------------- Handyman ----------------
    "Doors and locks": dict(
        photo="handy",
        lead="Doors that stick, drop or will not lock, fixed. New handles and locks fitted.",
        about="A door that drags, will not close or has a loose handle is one of the most common jobs on the list. We adjust, repair and replace doors and their hardware so they open, close and lock the way they should.",
        incl=["Sticking and dropped doors adjusted", "Hinges replaced and tightened", "Handles, latches and locks fitted", "Door stops and closers", "Sliding door rollers and tracks", "Screen and security door repairs"],
        note="If a lock needs rekeying or a master key system, we will tell you when to call a locksmith."),
    "Walls and plaster": dict(
        photo="walls",
        lead="Holes, dents and cracks in walls and ceilings patched and made ready for paint.",
        about="Door handle holes, old picture hooks, dents from moving furniture and small cracks all add up. We patch and sand walls and ceilings back to a smooth finish, which is ideal before an inspection, a sale or a fresh coat of paint.",
        incl=["Holes and dents patched", "Small crack repairs", "Picture hook and anchor holes filled", "Cornice and corner touch-ups", "Sanding ready for paint", "Small plasterboard replacements"],
        note="We focus on small to medium repairs. Tell us the size of the area when you ask for a quote. Photos help."),
    "Floors, skirting and architraves": dict(
        photo="floors",
        lead="Damaged skirting, architraves and floor trims repaired or replaced.",
        about="Skirting boards and architraves get knocked by vacuums, furniture and pets. We repair or replace damaged lengths, fix loose trims and finish the edges so everything looks neat again.",
        incl=["Skirting board repairs and replacement", "Architraves around doors and windows", "Floor trims and transition strips", "Loose or lifting boards secured", "Scotia and quad edging", "Gaps filled and finished"],
        note="Send us a photo and rough lengths and we can usually quote without a visit."),
    "Assembly and mounting": dict(
        photo="assembly",
        lead="Flat-packs built, TVs mounted, and shelves and fixtures put up properly.",
        about="Save the weekend and the frustration. We assemble flat-pack furniture, mount TVs and shelves securely to the right fixings, and put up the fixtures that have been sitting in the garage.",
        incl=["Flat-pack furniture assembly", "TV wall mounting", "Shelves and floating shelves", "Mirrors, art and picture rails", "Curtain rods and hooks", "Outdoor fixtures and letterboxes"],
        note="We mount the bracket and the TV. Any new power points or hidden cabling need a licensed electrician."),
    "Cupboards, kitchens and bathrooms": dict(
        photo="kitchens",
        lead="Hinges, doors, drawers, fittings and small repairs in kitchens and bathrooms.",
        about="Sagging cupboard doors, broken drawer runners and loose fittings make a kitchen or bathroom feel worn. We repair and replace the hardware so everything works smoothly again.",
        incl=["Cupboard hinges and doors adjusted", "Drawer runners replaced", "New handles and knobs", "Towel rails, hooks and holders", "Shelving and pantry fittings", "Mirror and cabinet mounting"],
        note="Plumbing and electrical work need licensed trades. We look after the fittings, hardware and carpentry."),
    "Decks and balustrades": dict(
        photo="decks",
        lead="Deck boards, steps and balustrades repaired so your outdoor area is safe and solid.",
        about="Timber decks move with the weather. Loose or cracked boards, wobbly balustrades and worn steps can become a safety issue. We replace damaged boards, secure balustrades and handrails, and can pressure clean the deck in the same visit.",
        incl=["Damaged deck boards replaced", "Loose boards re-fixed", "Balustrade and handrail repairs", "Steps and stair treads", "Lattice and screening", "Pressure clean to finish"],
        note="For structural problems with posts or bearers, we will let you know if a builder or engineer is needed."),
    "Fences and gates": dict(
        photo="fences",
        lead="Broken palings, leaning sections, sagging gates and latches repaired.",
        about="Storms, dogs and age all take a toll on fences. We replace palings and rails, fix sagging gates, and fit new latches and hinges so your yard is secure again.",
        incl=["Paling and rail replacement", "Sagging gates rehung", "Gate latches, hinges and closers", "Small fence section repairs", "Pool gate hardware adjustment", "Fence pressure cleaning"],
        note="Pool fences must meet safety rules. We can adjust gate hardware, but you may still need a pool safety inspection."),
    "Gutters and roofline": dict(
        photo="clean",
        lead="Small repairs to gutters, downpipes and the roofline to keep water where it should go.",
        about="Leaking joints, loose brackets and dropped downpipes cause water damage if they are left. We do small repairs along the gutters and roofline, and can clean the gutter faces at the same time.",
        incl=["Loose gutter brackets refixed", "Downpipe repairs and reconnection", "Small leaking joints sealed", "Fascia board repairs", "Gutter guard fixing", "Gutter face cleaning"],
        note="We do small repairs only. Full gutter replacement or roof work needs a roofer."),
    "Windows, screens and blinds": dict(
        photo="laundries",
        lead="Fly screens, window hardware and blinds fitted and repaired.",
        about="Torn fly screens and broken blinds are easy to put off. We re-mesh screens, fix window catches and winders, and fit or repair blinds and curtain hardware.",
        incl=["Fly screen re-meshing", "New screens fitted", "Window catches and winders", "Blinds fitted and repaired", "Curtain tracks and rods", "Sliding window tracks"],
        note="Send photos and sizes of the screens or blinds for the quickest quote."),
    "Lawns and hedging": dict(
        photo="homeowners",
        lead="Mowing, edging, hedging and garden tidy-ups.",
        about="Whether it is a one-off tidy before guests or an overgrown rental between tenants, we mow, edge, trim hedges and clear green waste so the yard looks cared for.",
        incl=["Mowing and edging", "Hedge trimming", "Garden bed tidy-ups", "Weeding", "Green waste removal", "Overgrown yard clean-ups"],
        note="Book it with a pressure clean for the whole outside of the property in one visit."),
    "Rental, sale and moving packages": dict(
        photo="property-managers",
        lead="End-of-lease repairs, pre-sale touch-ups and moving jobs, sorted in one booking.",
        about="Moving out, selling or getting a rental ready for new tenants usually comes with a long list. Send us the list, or the entry or exit report, and we will quote it all as one fixed price so it is done in one go.",
        incl=["End-of-lease patching and repairs", "Doors, locks and screens", "Picture hook holes filled", "Pressure cleaning of driveways and paths", "Lawns and garden tidy-ups", "Flat-pack assembly and mounting"],
        note="Property managers and agents can send the report straight through and we will quote from it."),
    "Painting": dict(
        photo="painting",
        lead="Touch-ups, feature walls, doors, trims and small painting jobs, done neatly.",
        about="A fresh coat of paint is one of the quickest ways to lift a room or get a property ready for sale or new tenants. We prepare the surface properly, protect your floors and furniture, and leave clean, sharp edges. It pairs well with our wall and plaster repairs, so patching and painting can be done in the same booking.",
        incl=["Touch-ups after patching and repairs", "Feature walls and single rooms", "Doors, door frames and architraves", "Skirting boards and trims", "Fences, gates and outdoor timber", "Preparation, sanding and masking"],
        note="Tell us the rooms or areas, and whether you have the paint colour, when you ask for a quote. Photos help us quote accurately."),
    "Pet doors": dict(
        photo="petdoor",
        lead="Pet doors fitted so your dog or cat can come and go without you getting up.",
        about="A well-fitted pet door gives your pet freedom and saves you opening the door all day. We cut and fit the pet door neatly at the right height for your pet, seal around it and make sure the door still opens, closes and locks properly.",
        incl=["Pet doors in timber and hollow-core doors", "Pet doors in fly screen doors", "Pet doors in security screen doors", "Correct height for your pet", "Neat cut-out and sealed edges", "Removal of old or broken pet doors"],
        note="Fitting a pet door into glass needs a glazier. Let us know the door type and your pet's size when you ask for a quote."),
}

FAQ_COMMON = [
    ("How do I get a price?", "Send us the job through the quote form, or call or text a few photos. We give you one fixed price in writing before any work starts. Quotes are free."),
    ("Do you charge by the hour?", "No. Every job is one fixed price, and the call-out is already included."),
    ("Can I add other jobs to the same visit?", "Yes. We do pressure cleaning and handyman work, so you can book both together and get it all done in one visit."),
]

# Service-specific FAQs. Answers stay general where timing or results depend on the job.
SVC_FAQS = {
    "Driveways and concrete": [
        ("Can you remove oil stains from my driveway?", "We treat oil and tyre marks as part of the clean. Fresh stains usually lift well. Old stains that have soaked into the concrete can often be lightened but not always removed completely, and we will tell you what to expect when we quote."),
        ("Will pressure cleaning damage my concrete?", "No. We match the pressure and nozzle to the surface, and take extra care with older or exposed aggregate concrete."),
        ("Do I need to move my car?", "Yes, please move cars, bins and pot plants off the area before we arrive, so we can clean the whole surface evenly."),
        ("Do you seal the driveway afterwards?", "No. We do not offer concrete sealing."),
        ("How long does the clean last?", "That depends on shade, trees and traffic. Most driveways stay noticeably cleaner for a long time, but shaded areas can grow mould again sooner."),
    ],
    "Pavers and outdoor areas": [
        ("Will cleaning wash the sand out of my paver joints?", "Some loose sand can come out of joints during a clean. We take care to keep it to a minimum and will point out if your joints are already low."),
        ("Do you re-sand or seal pavers?", "No. We do not offer paver re-sanding or sealing."),
        ("Can you clean around my pool?", "Yes. We clean pool surrounds and coping, and take care to keep dirty water and debris out of the pool."),
        ("Do I need to move outdoor furniture?", "If you can move furniture and pot plants off the area beforehand, it helps. Let us know if there is anything heavy and we will work around it."),
    ],
    "Black stain and mould removal": [
        ("What are the black spots on my concrete?", "Usually mould, mildew or lichen. They are very common in the Redlands because of the humidity and shade."),
        ("Why does pressure alone not remove them?", "The growth roots into the surface, so pressure on its own often leaves a shadow behind. Treating the area first gives a much better, more even result."),
        ("Will the black spots come back?", "Over time, yes, especially in damp and shaded areas. Treating it properly slows the regrowth down."),
        ("Is the treatment safe for my garden and pets?", "We take care around gardens and rinse areas down after treatment. Keep pets inside while we work and until the area is dry."),
    ],
    "House soft washing": [
        ("What is the difference between soft washing and pressure cleaning?", "Soft washing uses low pressure and a cleaning solution to lift dirt and mould. It is the safe way to clean painted, rendered and clad walls without damaging them."),
        ("Is soft washing safe for render and paint?", "Yes. That is exactly why we use low pressure on walls and eaves. Paint that is already flaking or failing may lift, and we will point that out before we start."),
        ("Do I need to be home?", "Not usually. We need access to the outside of the house and a working outdoor tap. Please close all windows and doors on the day."),
        ("Do you clean the roof as well?", "No. We do not clean roofs. Soft washing covers the walls, eaves and outside surfaces of the house."),
    ],
    "Gutters and pergolas": [
        ("What causes the black streaks on my gutters?", "Usually a mix of dirt, pollution and mould that builds up on the outside face of the gutter. It needs cleaning off, as it will not wash away with rain."),
        ("Do you clean out the inside of the gutters?", "Tell us what you need when you ask for a quote. Our focus is the outside faces, fascias and pergolas, and we will confirm the scope in writing."),
        ("Can you clean timber pergolas?", "Yes. We use a lower pressure on timber so we clean it without furring or damaging the wood."),
        ("Can you fix a loose gutter while you are there?", "Yes. Small gutter and downpipe repairs are part of our handyman work, so we can clean and repair in the same visit."),
    ],
    "Exterior windows": [
        ("Do you clean the inside of the windows?", "No. We clean the outside of windows only. We do not offer interior window cleaning."),
        ("Do you clean the window tracks?", "Yes. Clearing the tracks and wiping the frames and sills is part of the job."),
        ("Can you clean windows on a two-storey home?", "Ask us when you request a quote. Access depends on the house, and we will tell you what we can safely reach."),
        ("Can you fix my fly screens at the same time?", "Yes. Fly screen repairs are part of our handyman work, so both can be done in one visit."),
    ],
    "Pre-sale property package": [
        ("How far ahead of photos should I book?", "As early as you can. Tell us your photo or open home date when you ask for a quote and we will plan the work around it."),
        ("Can my agent organise it for me?", "Yes. Agents can request the quote and we will send the fixed price in writing for you to approve."),
        ("What if the property also needs small repairs?", "Add them to the same booking. Patching, doors, screens and touch-ups can all be done in the one visit."),
        ("Do I need to be home?", "Not for most outdoor work. We just need access and a working outdoor tap."),
    ],
    "Commercial and body corporate": [
        ("Can you work outside our trading hours?", "Yes, we can schedule work around your business or residents. Tell us what suits when you ask for a quote."),
        ("Can you do regular cleans?", "Yes. We can quote a one-off clean or regular visits, each as a fixed price."),
        ("Do you provide written quotes for committee approval?", "Yes. Every job is quoted as one fixed price in writing, which makes approvals simple for managers and committees."),
        ("Can you also handle small repairs in common areas?", "Yes. Our handyman work covers doors, locks, fences, gates and small repairs, so cleaning and upkeep can be done together."),
    ],
    "Doors and locks": [
        ("Why does my door stick?", "Usually because the house has moved, the hinges have loosened or the door has swelled with humidity. We find the cause and adjust or plane the door so it closes properly."),
        ("Can you fit a lock I have already bought?", "Yes. We can fit handles and locks you supply, or we can include them in the quote."),
        ("Can you rekey my locks?", "Rekeying is locksmith work. We will tell you if your job needs a locksmith."),
        ("Do you repair sliding doors?", "Yes. We replace rollers, clean and adjust tracks, and fix catches so sliding doors run smoothly."),
    ],
    "Walls and plaster": [
        ("Can you fix a hole from a door handle?", "Yes. It is one of the most common jobs we do. We patch it, sand it smooth and leave it ready for paint."),
        ("Do you paint the patch afterwards?", "Let us know when you ask for a quote. We will confirm in writing exactly what is included."),
        ("Can you match an existing wall texture?", "We do our best to blend repairs into the surrounding wall. Heavily textured finishes can be harder to match, and we will tell you before we start."),
        ("How do I get a quote for wall repairs?", "Send us a photo of each area with something in the shot for scale, like a power point. That is usually enough to quote."),
    ],
    "Floors, skirting and architraves": [
        ("Can you match my existing skirting boards?", "We source the closest profile available. Some older profiles are no longer made, and we will talk through the options when we quote."),
        ("Can you fix gaps between the skirting and the floor?", "Yes. We re-fix loose skirting and fill and finish gaps so the edge looks neat."),
        ("Do you replace whole floors?", "No. We do repairs and trims rather than full floor replacements."),
        ("Can you quote from photos?", "Usually, yes. Send photos and rough lengths of the damaged sections."),
    ],
    "Assembly and mounting": [
        ("Can you mount a TV on any wall?", "Most walls, yes. We find the right fixings for plasterboard, timber or brick, and tell you if a wall is not suitable for the weight."),
        ("Can you hide the TV cables in the wall?", "Running new power or cabling in the wall needs a licensed electrician. We mount the bracket and TV and can tidy cables on the outside of the wall."),
        ("Do I need to supply the brackets and fixings?", "You can, or we can include them in the quote. Let us know when you ask for a price."),
        ("Can you take away the packaging?", "Let us know and we will include it in the quote."),
    ],
    "Cupboards, kitchens and bathrooms": [
        ("Can you fix a cupboard door that will not close?", "Yes. Most of the time it is a loose or worn hinge that needs adjusting or replacing."),
        ("Can you replace my drawer runners?", "Yes. We measure the existing runners and fit replacements so drawers slide properly again."),
        ("Do you do plumbing?", "No. Plumbing needs a licensed plumber. We look after the hardware, fittings and carpentry."),
        ("Is this the same as a renovation?", "This page is for repairs and fittings. For bigger upgrades, see our small renovations page."),
    ],
    "Decks and balustrades": [
        ("Can you match my existing deck boards?", "We source the closest match we can. New boards can look different at first until they weather in."),
        ("My balustrade is wobbly. Is that a safety issue?", "It can be. A loose balustrade should be checked and secured as soon as possible. Send us a photo and we will advise."),
        ("Can you clean the deck as well?", "Yes. We can pressure clean the deck after the repairs, in the same visit."),
        ("What if the problem is structural?", "If posts, bearers or joists are damaged, we will tell you if a builder or engineer needs to look at it."),
    ],
    "Fences and gates": [
        ("Can you replace a few palings instead of the whole fence?", "Yes. We replace damaged palings and rails so you do not need a whole new fence."),
        ("Why does my gate drag on the ground?", "Usually the hinges have loosened or the post has moved. We rehang and adjust the gate so it swings and latches properly."),
        ("Do you do pool fence gates?", "We can adjust and replace gate hardware. You may still need a pool safety inspection, depending on your situation."),
        ("Who pays when the fence is shared with a neighbour?", "That is between you and your neighbour. We are happy to quote so you both have a fixed price to discuss."),
    ],
    "Gutters and roofline": [
        ("Can you fix a leaking gutter joint?", "Small leaking joints can usually be repaired. If the gutter is rusted through, it may need replacing, and we will tell you."),
        ("Do you replace whole gutters?", "No. We do small repairs. Full gutter replacement or roof work needs a roofer."),
        ("My downpipe has come loose. Can you fix it?", "Yes. We reconnect and secure downpipes so water drains where it should."),
        ("Can you clean the gutters at the same time?", "We can clean the outside faces of gutters as part of our pressure cleaning, in the same visit."),
    ],
    "Windows, screens and blinds": [
        ("Can you re-mesh my existing fly screens?", "Yes, if the frame is in good condition. Otherwise we can arrange a new screen."),
        ("Can you fit blinds I have bought?", "Yes. We fit blinds you supply, or we can include them in the quote."),
        ("My window winder is broken. Can you fix it?", "Yes. Send us a photo of the winder or catch so we can bring the right part."),
        ("Do you clean windows too?", "Yes, the outside of windows, as part of our pressure cleaning services."),
    ],
    "Lawns and hedging": [
        ("Do you take away the green waste?", "Let us know when you ask for a quote. We will confirm in writing whether green waste removal is included."),
        ("Can you do regular mowing?", "Ask us. We can quote one-off tidy-ups or regular visits."),
        ("Can you tidy up a really overgrown yard?", "Yes. Send us photos and we will quote it as one fixed price."),
        ("Can you pressure clean at the same time?", "Yes. Book both together and the whole outside of the property gets done in one visit."),
    ],
    "Rental, sale and moving packages": [
        ("Can you quote from my entry or exit report?", "Yes. Send the report or a list of the items, with photos if you have them, and we will quote it all as one fixed price."),
        ("Do you work with property managers?", "Yes. Property managers can request quotes and approve work directly."),
        ("Can you do everything in one visit?", "In most cases, yes. Repairs, pressure cleaning and garden tidy-ups can all be booked together."),
        ("Do I need to be there?", "Not always. We can arrange access with you or your property manager."),
    ],
    "Painting": [
        ("Do you supply the paint?", "We can supply it, or use paint you already have. Let us know when you ask for a quote and we will confirm it in writing."),
        ("Can you patch the walls before painting?", "Yes. Wall and plaster repairs are part of our handyman work, so we can patch and paint in the same booking."),
        ("Do I need to move furniture out?", "Moving small items helps. We cover floors and larger furniture and work around them."),
        ("How do I get a painting quote?", "Tell us the rooms or areas, roughly how big they are, and send a few photos. We will give you one fixed price in writing."),
    ],
    "Pet doors": [
        ("Do I need to buy the pet door first?", "You can supply one, or we can include it in the quote. If you are buying it yourself, choose the size to suit your pet's shoulder height and width."),
        ("Can you fit a pet door into a security screen door?", "Yes. We can fit pet doors into many fly screen and security screen doors. Send us a photo of the door so we can confirm."),
        ("Can you put a pet door in glass?", "Cutting glass needs a glazier. We will tell you if your door needs one."),
        ("Will my door still lock?", "Yes. We fit the pet door so your door still opens, closes and locks as normal. Many pet doors also have their own locking flap."),
    ],
}

