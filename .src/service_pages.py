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
}

FAQ_COMMON = [
    ("How do I get a price?", "Send us the job through the quote form, or call or text a few photos. We give you one fixed price in writing before any work starts. Quotes are free."),
    ("Do you charge by the hour?", "No. Every job is one fixed price, and the call-out is already included."),
    ("Can I add other jobs to the same visit?", "Yes. We do pressure cleaning and handyman work, so you can book both together and get it all done in one visit."),
]
