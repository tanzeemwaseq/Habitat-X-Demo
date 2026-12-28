# **HabitatX Website — Design Guidelines, Do's & Don'ts**

**Design direction:** Subtle minimalism, editorial presentation, structured project discovery, and straightforward client engagement.

The website should position HabitatX as a professional architecture, interior, and landscape design studio. It should showcase the firm's work, explain its services, help prospective clients understand approximate design costs, and make contacting the studio straightforward.

The following guidelines should serve as the design and development reference for the website.

## **Global development principle — Mobile-first**

**Mobile-first development is mandatory.** All design and development must begin with the smallest practical screen size, then progressively enhance the layout and experience for tablets and desktops.

Mobile responsiveness is a foundational requirement, not a final optimization step. This principle applies to every page, component, interaction, and feature throughout the website.

# **1. Do's — What the website should have**

## **A. Visual design and overall experience**

Design priorities

1\. **Maintain a clean, minimal aesthetic.**

- Use Soft Grey `#E9E9E9` as the primary light background.
- Use Warm Sand `#D1C485` as a restrained accent for highlights and CTA details.
- Use Black `#000000` for headings and primary typography.
- Maintain generous whitespace between sections.
- Let architectural photography provide most of the visual impact.

2\. **Use consistent typography.**

- Establish a clear hierarchy between headings, subheadings, body text, and captions.
- Use no more than two complementary font families.
- Ensure readability across desktop and mobile.

3\. **Prioritize high-quality architectural imagery.**

- Use large photographs and renders.
- Maintain consistent image ratios within project grids. Showcase cards (projects, team, video thumbnails) use a compact 1:1 frame; heroes, project-detail galleries, and the video player may stay landscape.
- Avoid excessive overlays, borders, and decorative elements.

4\. **Prioritize mobile-first responsive design.**

- Always follow a mobile-first development approach.
- Start with mobile layouts and progressively adapt them for tablet and desktop screens.
- Use flexible grids, spacing, typography, and image dimensions.
- Ensure navigation, galleries, forms, calculators, and interactive components work naturally on touch devices.
- Maintain appropriate readability, spacing, and visual hierarchy across screen sizes.
- Avoid horizontal overflow, clipped content, overlapping elements, and unnecessarily compressed layouts.
- Test every significant page and component at mobile, tablet, and desktop screen sizes.
- Optimize images and assets for mobile performance.

5\. **Maintain consistent spacing and alignment.**

- Establish reusable spacing rules.
- Align headings, project cards, and content sections consistently.
- Avoid arbitrary variations in section widths.

## **B. Navigation and page organization**

1\. **Create separate pages for each primary navigation section.**

Recommended navigation:

| Navigation     | Page                               |
| -------------- | ---------------------------------- |
| Home           | Homepage                           |
| Projects       | Project portfolio                  |
| Services       | Architecture, Interior, Landscape  |
| Studio         | About and philosophy               |
| Meet the Team  | Founders and studio team           |
| Cost Estimator | Preliminary design cost calculator |
| Contact        | Contact and appointment booking    |

Each navigation item should lead to a dedicated page, not simply scroll to a section on the homepage.

2\. **Keep navigation simple.**

- Use familiar labels.
- Maintain a consistent header across pages.
- Make the contact option easy to find.
- Use a clear mobile navigation menu.
- Keep the header compact: 64px from 768px wide, 56px below that.
- At the top of a page the header is transparent and scrolls away with the content. It slides back in, fixed, after 50vh of scrolling (or at the end of pages too short to scroll that far).
- Show horizontal links from 768px wide. Below that, use the hamburger panel with the same links.
- Keep Contact as a plain link in the header, not a button.

3\. **Use breadcrumbs where appropriate.**

Example:

`Home > Projects > Architecture > Project Name`

This is especially useful for project detail pages.

4\. **Include a consistent footer.**

- Contact information.
- Office location.
- Social media links.
- Main navigation links.
- Copyright information.

## **C. Projects and portfolio presentation**

High priority

This should be one of the strongest parts of the website.

1\. **Separate Architecture and Interior projects.**

Recommended project structure:



**PROJECTS**


**Architecture**


**Interior**


2\. **Create individual project detail pages.**

Each project should ideally include:

- Project name.
- Project category.
- Location.
- Project year, if available.
- Project status.
- Scope of work.
- Short project description.
- Photography, renders, and drawings.

3\. **Use curated project selections on the homepage.**

- Display approximately 6–8 selected projects.
- Include a View All Projects link.
- Prioritize projects that demonstrate different capabilities.

4\. **Provide category filtering.**

- Architecture.
- Interior.
- Landscape.
- Optionally, residential, commercial, and institutional filters within Architecture.

5\. **Include project status where relevant.**

- Completed.
- Ongoing.
- Conceptual.
- Unbuilt.

Only use statuses that accurately represent the work.

## **D. Hero section and slideshow**

1\. **Use a strong hero image or slideshow.**

- Prefer high-quality architectural photography or renders.
- Avoid generic stock imagery.
- Use subtle transitions.
- Keep text minimal.

2\. **If the hero contains a slideshow, it must have navigation controls.**

- Previous and next arrows.
- Slide indicators or pagination dots.
- Pause/resume control if autoplay is enabled.
- Touch/swipe support on mobile.
- Keyboard-accessible controls.

3\. **Do not make the slideshow difficult to control.**

- Avoid excessively fast transitions.
- Avoid automatically changing slides too frequently.
- Respect reduced-motion preferences.
- Keep text readable across all slides.

4\. **Provide a clear introductory statement.**

Suggested direction:

*HabitatX — Architecture | Interior | Landscape*

Follow it with a concise description and an optional Explore Projects action.

## **E. Preliminary design cost calculator**

Recommended feature

A preliminary cost calculator can be a useful lead-generation feature. However, it should be positioned as an estimation tool, not a quotation system.

**Architecture and Interior calculators must be separate.**

**PRELIMINARY DESIGN COST ESTIMATOR**



**Architecture Calculator**

Estimate architectural design fees.



**Interior Calculator**

Estimate interior design fees.

**Suggested Architecture inputs**

- Project type (residential, commercial, etc.).
- Number of floors.
- Approximate floor area (sq. ft.).
- Project location.
- Required scope of work.

  **Suggested Interior inputs**
- Property type.
- Total interior area (sq. ft.).
- Number of rooms or spaces.
- Project location.
- Required scope of work.

  Illustrative interface structure — actual pricing formulas and rates must be supplied and approved by HabitatX.

Additional guidelines:

1. Ask only for information necessary to calculate an estimate.
2. Clearly state whether the estimate covers design fees only or includes other services.
3. Display an estimated price range rather than implying an exact quotation.
4. Explain that the final fee depends on project requirements and consultation.
5. Include a Request Detailed Quotation button.
6. Allow the visitor to submit their details to receive a follow-up.

**Important:** Do not invent pricing rates. HabitatX must establish the pricing model before implementation.

## **F. Contact and appointment booking**

High priority

Provide a dedicated Contact page with two appointment options:

[Architekt adaptujący – jak wybrać i ile kosztuje](https://images.openai.com/static-rsc-4/98N_jesszzMUPoUJbKMaaM-CZ_4SSv5MtTDLa2R7wc1Z2mhjBMjHJMqXz6NYK8slQKpRk21w8i6KxN_IZ69PLcakIPssm4BwaM5_mpLSECB479Lg0KDa5LMV8a5LDiYagsEANn8bwLqTdcj4zFCf1JsNbFo6njkIgziiVGl5pdE?purpose=inline)

**Google Meet**

Remote consultation.

[Baufritz Luxury Extensions | Prefab House Extensions](https://images.openai.com/static-rsc-4/IOGSSBD8xJJFbdEkquvFx0AsImAlRIvwOLunRDZkDW0NknrHLMs2ACJYStWlLZFHq6H4LpNj0oA2jIBf6e0Inozc-HryrgCwS6zcE8YTNV52H4tXJhEj5puhb_4l2cVfV4pK05hZ5rsA0-WWC_ekFA76688SmfScXjztPoNGQ4w?purpose=inline)

**In-person meeting**

Visit the HabitatX office.

Recommended booking flow:

1. Visitor chooses Google Meet or in-person meeting.
2. Visitor selects an available date and time.
3. Visitor provides contact details.
4. Visitor provides a brief description of the project.
5. Appointment request is submitted.
6. HabitatX receives the request through email or WhatsApp.
7. HabitatX confirms the appointment.

**Additional requirements:**

- Include a WhatsApp contact button.
- Include a direct email link.
- Display office location and a map if applicable.
- Clearly distinguish appointment requests from confirmed bookings.

For Google Meet, the meeting link should be generated or shared after confirmation, unless an actual scheduling integration is implemented.

## **G. English and Bangla language support**

Provide a language toggle in the header.

**HABITATX**

ENবাংলা

# **Spaces shaped by purpose.**

Architecture · Interior · Landscape

Illustrative language-switching control.

Recommendations:

- Prefer manually translated English and Bangla content.
- Keep project names and proper nouns consistent.
- Ensure Bangla typography renders correctly.
- Maintain the same layout and functionality across both languages.

**Google Translate vs manual translation:**

| Approach                           | Recommendation           |
| ---------------------------------- | ------------------------ |
| Google Translate widget            | Quick temporary solution |
| Manual Bangla translations         | Preferred                |
| Proper multilingual implementation | Best long-term solution  |

For a professional architectural firm's website, manually translated content is preferable because automated translation can produce awkward terminology and inconsistent brand communication.

## **H. Portfolio and brochure PDF downloads**

Include a downloadable PDF portfolio or company profile.

**HabitatX — Company Profile**

Architecture · Interior · LandscapePDF · Downloadable portfolio

**Suggested contents**

- Studio introduction.
- Design philosophy.
- Services.
- Selected projects.
- Project photographs and descriptions.
- Team information.
- Contact details.

Implementation guidelines:

1. Include a Download Portfolio button on the Studio page.
2. Optionally include it on the homepage and Contact page.
3. Use a professionally designed PDF with consistent branding.
4. Optimize the PDF file size.
5. Make the download accessible on mobile.
6. Keep the PDF updated when the portfolio changes.

# **2. Don'ts — What to avoid**

| Area          | Don't                                                                                    |
| ------------- | ---------------------------------------------------------------------------------------- |
| Visual design | Don't use excessive gradients, shadows, borders, or decorative effects.                  |
| Typography    | Don't use too many font families or inconsistent heading sizes.                          |
| Homepage      | Don't put every piece of company information on the homepage.                            |
| Navigation    | Don't overload the navbar with too many top-level links.                                 |
| Projects      | Don't mix architecture and interior projects without clear categorization.               |
| Project cards | Don't overcrowd thumbnails with descriptions and specifications.                         |
| Images        | Don't use low-resolution, stretched, or irrelevant stock photographs.                    |
| Hero          | Don't use an uncontrolled autoplay slideshow without navigation controls.                |
| Animations    | Don't use excessive scroll animations, parallax, or distracting transitions.             |
| Content       | Don't use lengthy generic marketing statements.                                          |
| Calculators   | Don't present preliminary estimates as guaranteed quotations.                            |
| Pricing       | Don't display arbitrary or unapproved pricing formulas.                                  |
| Booking       | Don't imply an appointment is confirmed immediately when it is only a request.           |
| Translation   | Don't rely on automated translations as the final professional Bangla content.           |
| PDF           | Don't upload an outdated or excessively large portfolio document.                        |
| Mobile        | Don't sacrifice usability for desktop-oriented visual effects.                           |
| Responsive design | Don't treat mobile responsiveness as a final optimization step.                      |
| Mobile layout | Don't simply shrink desktop layouts to fit smaller screens.                               |
| Mobile usability | Don't sacrifice functionality, readability, or accessibility on smaller screens.      |
| Mobile navigation | Don't use desktop-oriented navigation patterns that are awkward on touch devices.    |
| Mobile overflow | Don't allow unintended horizontal scrolling, clipped content, or overlapping elements.  |
| Performance   | Don't load every large project image immediately. Use optimized images and lazy loading. |

# **3. Design system guidelines**

These should become the foundation for consistent implementation.

## **Color palette**

Official HabitatX palette:

| Role | Color |
| ---- | ----- |
| Primary light / section backgrounds | Soft Grey `#E9E9E9` |
| Accent, highlights, CTA details | Warm Sand `#D1C485` |
| Secondary text, borders, muted elements | Taupe Grey `#8C8278` |
| Headings and primary typography | Black `#000000` |
| Dark sections, footer, contrast | Charcoal Brown `#44403C` |

Treat these as the design tokens in `public/styles.css`. Keep text contrast: sand fills use black type; charcoal and black fills use soft grey type.

## **Typography**

Suggested font pairing:

- English: Manrope or Inter.
- Bangla: Noto Sans Bengali.

Use:

- Large, restrained headings.
- Medium-weight section titles.
- Regular-weight body text.
- Small uppercase labels for project categories and metadata.

## **Layout and spacing**

| Element              | Guideline                    |
| -------------------- | ---------------------------- |
| Main content width   | 1120–1280px                  |
| Desktop side padding | 48–64px                      |
| Mobile side padding  | 20–24px                      |
| Section spacing      | 80–120px desktop             |
| Card gaps            | 12–20px in showcase grids    |
| Border radius        | Minimal, approximately 2–6px |
| Image ratios         | Square (1:1) on project, team, and video-thumbnail cards |
| Project card size    | About 148px on small screens, 216–224px on desktop |
| Team photo size      | About 140–192px; founders up to ~232px |
| Video thumbnails     | About 60–72px squares beside the player |
| Image hover          | ~15–20% charcoal/taupe veil on pointer devices; lift on hover; no veil on touch |

These are starting points, not rigid requirements. Responsive adjustments should be made based on actual content.

## **Interaction guidelines**

- Subtle hover effects on project, team, and video images: a light warm veil that clears, plus a 1.02 scale. Respect `prefers-reduced-motion` and skip the veil on touch devices.
- A persistent bottom-right contact prompt (“Let’s Discuss Your Project”) linking to Contact. No auto-opening popups. Hide it on the Contact page.
- Clear active navigation states.
- Smooth but restrained transitions.
- Visible keyboard focus states.
- Accessible contrast.
- Consistent button styles.
- No essential information hidden behind hover interactions.
- Clear form validation and submission feedback.

# **4. Recommended website structure**

Here is the consolidated sitemap incorporating the requested features.

**HOME**

Hero · Featured projects · In Motion · Compact studio · Persistent contact prompt

**PROJECTS**

- Architecture
- Interior
- Landscape
- Individual project pages

**SERVICES**

- Architecture
- Interior Design
- Landscape Design
- Service details

**STUDIO**

- About HabitatX
- Philosophy
- Design approach
- Team
- Download PDF

**COST ESTIMATOR**

- Architecture calculator
- Interior calculator
- Estimate summary
- Request quotation

**CONTACT**

Google Meet · In-person appointment · WhatsApp · Email

Visitors seeking to book appointments should input their basic contact information and set a booking date.

Shared elements: Header, language toggle, footer, responsive navigation.

# **5. Implementation priority**

Not every feature needs to be built simultaneously. I recommend the following phases.

| Priority  | Feature                               | Phase |
| --------- | ------------------------------------- | ----- |
| Essential | Mobile-first responsive foundation and design system | 1 |
| Essential | Homepage and navigation               | 1     |
| Essential | Separate project categories           | 1     |
| Essential | Individual project pages              | 1     |
| Essential | Studio and Services pages             | 1     |
| Essential | Contact information and WhatsApp      | 1     |
| High      | Portfolio PDF download                | 2     |
| High      | English/Bangla toggle                 | 2     |
| High      | Appointment request system            | 2     |
| High      | Architecture cost calculator          | 2     |
| High      | Interior cost calculator              | 2     |
| Optional  | Automated Google Meet scheduling      | 3     |
| Optional  | Project filtering and advanced search | 3     |
| Optional  | Work-in-progress and news sections    | 3     |

*The phases are implementation priorities, not a requirement to launch every feature in the same release.*

# **6. Important decisions to finalize before development**

A few requirements need business-side decisions before implementation:

1. **Cost calculation:** What are the approved architectural and interior design fee structures? Are they calculated per square foot, by project type, or by scope?
2. **Appointment management:** Who receives booking requests, and who confirms available dates?
3. **Bangla translation:** Will HabitatX provide translated content, or should it be prepared during development?
4. **Portfolio PDF:** Does an existing company profile or portfolio exist, or does it need to be created?
5. **Project information:** Which completed and ongoing projects can be publicly showcased, and which photographs/renders are approved for publication?

These decisions affect functionality and content more than the visual design itself.

**Final design principle:** HabitatX should feel like a thoughtfully curated architecture studio portfolio, not a template-driven corporate website. Keep the interface restrained, make project discovery effortless, organize services clearly, and treat cost estimation and appointment booking as useful supporting features rather than the center of the experience.