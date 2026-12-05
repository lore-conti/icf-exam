# Question review, December 2026

All questions were checked against the ICF documents that the ACC Exam currently tests:

| Document | Version |
|---|---|
| ICF Code of Ethics, Ethical Standards 1-28 and key definitions | 2020, rev. 06.25.21 |
| ICF Code of Ethics interpretive statements | for the 2020 Code |
| ICF Ethics FAQs | for the 2020 Code |
| ICF ethics case studies, Standards 1 and 2 | for the 2020 Code |
| ICF Core Competencies, competencies 1-8 and their numbered sub-points | 2019 |
| ICF Core Values | rev. 01.26.22 |
| ICF definition of coaching | as in the 2020 Code |
| Referring a Client to Therapy, one-sheet (Hullinger and DiGirolamo) | ICF, 2018 |

ICF published a new Code of Ethics (in force 1 April 2025) and updated Core Competencies (September 2025). The ACC Exam still tests the 2020 Code and 2019 competencies; the new PCC-MCC Exam uses the 2025 versions. If the ACC Exam moves to the 2025 documents, the Code citations need renumbering (the 2025 Code groups standards into sections 1.x to 5.x).

**Citation numbering.** Core Competency citations use the sub-points of the 2019 competencies (1.1 to 8.8). ICF's PCC markers use a different numbering (for example 6.7 is a marker for summarizing). Some original questions cited markers; they now cite competency sub-points like the rest.

## What changed

| Change | Questions |
|---|---|
| Keyed answer wrong or not defensible | 9 |
| Two or more options were correct | 10 |
| Near-duplicate replaced | 6 |
| Wording, typo or citation fix | 25 |
| Citation pointed to the wrong standard or competency | 10 (included above) |
| New questions | 37 (#231 to #267) |

Every explanation now ends with a precise source, for example `Source: ICF Code of Ethics, Standard 12` or `Source: Core Competency 5.6`.

**Length giveaway.** The correct option was the longest in 161 of the original 230 questions (70%). After rewording options it is the longest in 45 of 267 (17%), below the 25% you'd expect by chance, and never by more than 10%.

**Answer letters.** The app shuffles options on every question, so the letter of the answer in `quiz_data.py` no longer matters.

## Patterns worth knowing

- **Referral.** ICF's referral guidance names four reasons to refer: the issue is outside the coach's competence, interferes with daily functioning, blocks progress in coaching, or involves deep-seated emotions. It also says mental health is a spectrum, so watch duration, frequency and intensity, and consult a supervisor when unsure. Questions that keyed a referral for any emotion now ask the coach to explore and raise the concern first (#6, #8); questions with clear warning signs or blocked progress key referral, worded the way ICF recommends (#114, #120).
- **Confidentiality.** The Code makes confidentiality conditional on what was agreed and on the exceptions in Standard 5 (illegal activity, legal requirements, serious risk of harm), and its definition allows release with consent. Questions that promised unconditional confidentiality, or treated client consent as no basis for sharing, were fixed (#4, #73, #141).
- **Gifts.** The Code has no rule on gifts from clients. #167 now tests the conflict-of-interest standard, and #72 (an undisclosed gift as a violation) now tests misrepresenting credentials (Standard 20).
- **Scenario items #200 to #230** are in the style of ICF's sample questions. Their keyed answers hold up against the competencies; only citations, typos and option lengths changed.

## New questions

- **#231 to #235, Core Values:** the four values, what each covers, and how the ethical principles relate to them.
- **#236 to #253, Ethics FAQs:** billing for missed sessions, pro bono agreements, rates during a valid contract, minors and parents, references, visible calendars, record retention, hugs, sharing non-coaching expertise, dating a client, managers coaching people they evaluate, selling other products, unexpected referral gifts, continuing education, who owns the results, refunds, an assistant's breach, and listing a non-coaching degree.
- **#254 to #265, interpretive statements:** when a coaching relationship exists, notes on company devices, court orders, supervision, recording consent, data breaches, separate contracts, lapsed qualifications, the complaints process, value conflicts, belittling colleagues, and closing sessions.
- **#266 and #267, case studies:** starting before the agreement is signed, and a sponsor objecting to scope mid-engagement.

## Question by question

Numbers are 1-based, as shown in the app's "Question ref" line. Questions not listed kept their answer; their option wording or citation may have changed.

### Keyed answer wrong or not defensible

- **#4** A client feels anxious about sharing sensitive information in coaching. How can the coach address this concern effectively?  
  Keyed answer promised that everything stays confidential. The Code requires coaches to explain the limits of confidentiality (Standard 5), so an unconditional promise is wrong.
- **#6** A client repeatedly becomes emotional and unfocused during sessions. How should a coach proceed?  
  Keyed answer (pause and suggest therapy) treated strong emotion as a referral signal. The competencies expect the coach to work confidently with strong emotions (5.4) and explore them (6.4); referral is for concerns beyond coaching.
- **#8** A coach notices that a client seems distressed and has stopped progressing. What should the coach consider first?  
  Jumping to a therapy referral as the first step is not supported. Standard 8 asks the coach to notice that coaching is no longer adding value, then change the relationship or recommend other support.
- **#24** When a client's performance declines due to external stressors, a coach should:  
  Keyed answer (offer stress-management strategies) is advice-giving, not coaching.
- **#61** A client with high-stress levels has difficulty focusing on goals. The coach should:  
  Keyed answer framed the coach as offering stress-management strategies.
- **#72** Which action violates the ICF Code of Ethics?  
  The Code has no rule on gifts, and the cited Standard 12 is about referral fees. Replaced with a clear violation of Standard 20.
- **#86** How should a coach handle a client who struggles to focus on session goals?  
  Steering the client back to the original goal ignores CC 3.10: the coach keeps toward the desired outcome unless the client indicates otherwise.
- **#99** A client in a high-risk occupation discloses a safety issue that puts colleagues at serious risk of harm. How should the coach proceed?  
  Keyed answer (advise the client to tell the employer) is advice-giving and ignores the serious-risk-of-harm exception in Standard 5.
- **#167** What should a coach do if a client offers a valuable gift?  
  The Code has no rule requiring coaches to decline gifts. The relevant test is whether a conflict of interest arises (Standard 18).

### Two or more options were correct

- **#1** Which of the following is considered a violation of the ICF Code of Ethics?  
  Option A (sharing client information with a mentor) could also be a breach; Standard 12 is in Section I, not III.
- **#7** When establishing a coaching agreement, what key component must be included?  
  Payment and session duration are also agreement terms (Standard 1, CC 3.3), so three options were correct.
- **#73** When is it appropriate for a coach to break confidentiality?  
  Client permission (option B) is also a valid basis for sharing, so two options were correct. The explanation overstated the Code.
- **#75** Which of the following best demonstrates a conflict of interest in coaching?  
  Coaching a personal friend (option A) is also a potential conflict of interest.
- **#76** If a client's spouse asks for updates on the client's coaching progress, the coach should:  
  Asking the client whether updates may be shared (option C) was also defensible.
- **#82** Which competency includes partnering with the client to design actions and accountability that move them toward their goals?  
  'Set goals' also fits Establishes and Maintains Agreements (3.4), so two options were correct.
- **#88** A coach finds themselves attracted to a client. How should the coach proceed to maintain ethical practice?  
  Option C (stay professional) was also plausible, and the keyed answer skipped the step the Code describes: recognize the issue, seek support, and end the relationship if needed.
- **#92** A client's sponsor requests a copy of all coaching notes. How should the coach respond?  
  Option D (ask the client) was also defensible.
- **#94** If a coach recognizes that they cannot remain objective with a client, what is the most ethical course of action?  
  Option C (inform the client and decide together) was also defensible.
- **#141** Under which circumstance should a coach consider breaking confidentiality?  
  Client consent (option A) is also a valid basis for sharing. The explanation overstated the Code ('requires a coach to break confidentiality').

### Near-duplicate replaced

- **#126** Partnering with the client to summarize learning and close the session belongs to which competency? (was: Which coaching competency involves helping the client set and achieve goals?)  
  Near-duplicate of question 81.
- **#127** A coach gives pro bono clients shorter, less prepared sessions than paying clients. What does the ICF Code of Ethics say? (was: Which of the following best supports client motivation in the coaching process?)  
  Near-duplicate of question 83.
- **#128** A client wants to end the coaching engagement halfway through the agreed contract. What does the Code of Ethics require of the coach? (was: A client struggles to focus on their goals during coaching sessions. What is the best approach for the coach?)  
  Near-duplicate of question 85.
- **#131** A coach's assistant schedules sessions and has access to client files. What does the Code of Ethics require? (was: When a client becomes dependent on the coach to make decisions, the coach should:)  
  Near-duplicate of questions 19 and 38.
- **#132** A coach copies ICF members' contact details from the ICF directory to send marketing emails. How does this sit with the Code of Ethics? (was: Which of the following demonstrates active listening in coaching?)  
  Near-duplicate of question 65.
- **#139** A coach includes a colleague's published assessment tool in their workshop materials and presents it as their own. What is the issue? (was: How should a coach approach goal-setting with a client who is new to coaching?)  
  Near-duplicate of question 66.

### Wording, typo or citation fix

- **#14** Which of the following situations most clearly calls for referring the client to another professional?  
  Question said 'terminate'; the Code and competencies call for referral, not automatic termination.
- **#16** A coach realizes they have a personal bias against the client's profession. What is the best course of action?  
  Citation was wrong: Standard 4 is about how information is shared. Managing bias falls under Core Competency 2 (and Standard 25 on fairness).
- **#17** What should a coach do if a client requests a session that goes beyond the coach's area of expertise?  
  Citation was wrong (Standard 2 is the coaching agreement). Competence is Standard 20 and CC 1.7.
- **#27** The concept of 'partnering with clients' in coaching implies that:  
  Typo in the question ('spartnering').
- **#38** If a client's goals change mid-way through the coaching engagement, the coach should:  
  The coach should partner with the client, not adjust the plan alone.
- **#46** A coach frequently adapts their questions and techniques to align with the client's cultural context and personal preferences. Which competency is being demonstrated?  
  Option B misnamed the competency.
- **#77** Which statement accurately reflects the ICF definition of coaching?  
  The ICF definition of coaching is not part of Core Competency 1.
- **#90** If a coach becomes aware of illegal activities discussed by the client, what action should the coach take?  
  Explanation claimed an absolute duty to report. The Code says the coach may need to inform authorities, under the agreed limits of confidentiality.
- **#114** A coach has a client who appears increasingly anxious and stressed. What is the best course of action?  
  The original key (refer) was close: growing anxiety is one of the warning signs in ICF's referral guidance. The answer now follows ICF's referral steps: raise the concern, explore it, then refer.
- **#117** Which of the following stays within the boundaries of coaching?  
  The question was unclear ('is a coaching boundary').
- **#120** A client repeatedly discusses emotional struggles that disrupt progress. The coach should:  
  ICF's referral guidance lists emotional issues that block progress in coaching as a reason to refer, so the key stays referral, worded the way ICF recommends making it.
- **#155** When a client asks the coach for specific career advice, how should the coach respond?  
  Keyed answer said the coach 'suggests strategies'.
- **#177** When is it appropriate to end a coaching relationship?  
  Typo in option A.
- **#179** How should a coach handle a situation in which the client is seeking advice in an area outside of the coach's expertise?  
  Citation was wrong (Standard 12 is referral fees).
- **#182** A coach is offered a large bonus by a sponsor to prioritize their executive's coaching goals over the executive's personal development goals. How should the coach respond?  
  Citation was wrong (Standard 13 is consistent quality regardless of compensation).
- **#195** If a client requests coaching on a topic that the coach feels is outside their area of competence, what should the coach do?  
  Citation was wrong (Standard 18 is conflicts of interest).
- **#201** As an action step, your client mentions they will light a candle in a cathedral as a prayer to St. Anthony. What is the BEST way to react?  
  Explanation and source aligned on Core Competency 1.2 (the original 4.1 also mentions values and beliefs).
- **#202** Your client is talking negatively about their boss, calling them 'stupid'. How should you reflect back?  
  Corrupted quote characters in the question and option B.
- **#204** Your client's sponsor asks, 'Is your client making any progress?' at a networking event. How do you respond?  
  Corrupted quote characters in the question.
- **#211** Your client is excited about Formula 1 racing, which you find boring. What is the BEST way to respond?  
  The original cited PCC marker 5.4 (curiosity); the bank now cites competency sub-points throughout, where curiosity is 5.2.
- **#218** You notice a client’s behavioral pattern across sessions. How do you respond?  
  Cited 6.7, a PCC marker about summarizing; noticing patterns across sessions is competency 6.6.
- **#219** Your client brings up a personal dilemma that makes you uncomfortable. What is the BEST way to proceed?  
  Cited 4.6 (the coach's openness and vulnerability); managing one's own emotions is 5.3.
- **#220** Your client suddenly has an AHA moment during the session. What is the BEST response?  
  The original cited PCC marker 5.5 (silence); the competency sub-point is 5.6.
- **#221** Your client mentions plans to bring in external consultants for an issue. What is the BEST way to react?  
  Cited 6.5 (words, tone and body language); asking about what the client wants is 7.3.
- **#226** Your client is animatedly sharing a story and generating insights. What should you do?  
  The original cited PCC marker 6.7 (summarizing); the competency sub-point for summarizing learning is 8.6.

