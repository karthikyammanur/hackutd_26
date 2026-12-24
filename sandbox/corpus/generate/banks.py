"""Template banks for the synthetic corpus. Every org, name and number is fictional.

Scam wording stays at the level of public FTC, FBI and FCC awareness examples: it shows what a scam looks like,
with no rebuttals, resistance handling or detector evasion. Each method has a legitimate "twin" that shares its
topic and vocabulary, so the label can't be guessed from subject matter alone.

Keys: open, hook, ask, press (scam call); t_open, t_body, t_close (legitimate twin call);
sms (scam texts); t_sms (legitimate twin texts).
"""

BANKS = {
    "bank_fraud_department": {
        "open": [
            "This is {agent} in the fraud department at {bank}.",
            "Hello, {agent} from {bank} account security calling.",
            "Good afternoon, this is the {bank} fraud prevention unit.",
        ],
        "hook": [
            "We flagged a {big} wire leaving your checking account this morning.",
            "Someone in {city} just tried to use your debit card for {big}.",
            "Your online banking was accessed from a new device overnight.",
        ],
        "ask": [
            "Read me the code we just texted so I can reverse it.",
            "To protect your savings, move the balance into the secure holding account I'll give you.",
            "Give me your online banking password so I can lock the account.",
        ],
        "press": [
            "This has to happen in the next ten minutes.",
            "Don't mention this to the branch staff, they may be involved.",
            "Stay on the line with me until it's done.",
        ],
        "t_open": [
            "This is {agent} in the fraud department at {bank}.",
            "Hello, this is an automated fraud alert from {bank}.",
            "Good afternoon, {agent} from {bank} card services.",
        ],
        "t_body": [
            "We declined a {big} charge in {city} and want to know if it was you.",
            "Your card was used in {city} and we placed a temporary hold.",
            "We will never ask you for a code, PIN or password on this call.",
        ],
        "t_close": [
            "If you don't recognize it, hang up and call the number on the back of your card.",
            "You can also review it in the app whenever you have a moment.",
            "No money needs to move. We'll send a replacement card by mail.",
        ],
        "sms": [
            "{bank} ALERT: unusual sign-in on your account. Confirm now at {link}",
            "{bank}: your card ending {last4} is locked. Restore access at {link}",
            "Fraud dept: did you send {big}? Reply NO and a specialist will call you right away.",
        ],
        "t_sms": [
            "{bank}: Did you make a {small} purchase at {store}? Reply YES or NO. We will never ask for your PIN.",
            "{bank}: a new device signed in to your account. If this wasn't you, call the number on your card.",
            "{bank}: your card ending {last4} was used for {small}. Details are in the app.",
        ],
    },
    "phantom_hacker": {
        "open": [
            "This is {agent} with {tech} support about the alert on your computer.",
            "Hi, {agent} from {tech}. Your device reported a security incident.",
            "Your computer contacted us after a pop-up warning, this is {agent} at {tech}.",
        ],
        "hook": [
            "A foreign hacker has reached your accounts, so I'm connecting you with {bank}'s security team.",
            "Now I'm transferring you to {agent2} at {bank} because your funds are exposed.",
            "A federal agent will follow up to confirm your case number.",
        ],
        "ask": [
            "Move your savings to the safe government account we set up for you.",
            "Open your accounts on screen so we can check for unauthorized charges.",
            "Install the support program so we can see which accounts were hit.",
        ],
        "press": [
            "Do not tell anyone at the bank the reason for the transfer.",
            "You'll get a letter from the agency confirming this.",
            "This must be finished today before the hacker empties the account.",
        ],
        "t_open": [
            "This is {agent} with {tech} support returning your ticket.",
            "Hi, {agent} from {tech} about the repair you booked.",
            "Thanks for calling {tech}, this is {agent}.",
        ],
        "t_body": [
            "Your scan finished and the warning you saw was an ordinary advertisement.",
            "I'm transferring you to our billing team for the question on your renewal.",
            "We don't call about hacked bank accounts, and we'd never ask you to move money.",
        ],
        "t_close": [
            "If you're worried about your bank account, call the number on your statement.",
            "Your ticket is closed and there's nothing to pay.",
            "You can uninstall the trial from settings any time.",
        ],
        "sms": [
            "{tech} Security: virus detected on your device. Call {phone} immediately.",
            "{bank} and {tech} joint alert: your funds are at risk. Call case officer at {phone}.",
            "Federal notice: your accounts are under review after a hacking incident. Call {phone}.",
        ],
        "t_sms": [
            "{tech}: your repair ticket {last4} is ready for pickup.",
            "{tech}: your subscription renews on {date}. Manage it at {t_link}",
            "{tech}: we never ask you to move money or install remote tools by text.",
        ],
    },
    "government_impersonation": {
        "open": [
            "This is Officer {last} with the {agency}.",
            "You are receiving this call from the {agency} regarding a legal matter.",
            "This is Deputy {last}, {agency}, calling about case {last4}.",
        ],
        "hook": [
            "There is a warrant for your arrest over a missed court date.",
            "Your Social Security number has been suspended for suspicious activity.",
            "You owe {big} in back taxes and a lawsuit has been filed.",
        ],
        "ask": [
            "You can settle the fine today at a bitcoin ATM.",
            "Confirm your Social Security number so we can clear this up.",
            "Purchase prepaid cards for {big} and read me the numbers.",
        ],
        "press": [
            "Officers will come to your home tonight otherwise.",
            "Do not hang up or you will be held in contempt.",
            "Do not discuss this with anyone until it is resolved.",
        ],
        "t_open": [
            "This is the {agency} calling about your appointment.",
            "Hello, this is {agent} from the {agency} records office.",
            "This is a courtesy reminder from the {agency}.",
        ],
        "t_body": [
            "Your jury summons was mailed and the date is {date}.",
            "Your renewal paperwork was received and is being processed.",
            "We don't take payments over the phone and we never ask for gift cards.",
        ],
        "t_close": [
            "Any notice will come by mail, and you can check it on the official website.",
            "If you have questions, call the number printed on your letter.",
            "There is nothing you need to do today.",
        ],
        "sms": [
            "{agency}: final notice of legal action on your SSN. Call {phone} today.",
            "{agency}: your benefits are suspended. Verify identity at {link}",
            "Warrant notice: pay your outstanding fine of {big} at {link} to avoid arrest.",
        ],
        "t_sms": [
            "{agency}: your appointment is on {date} at {time}. Bring a photo ID.",
            "{agency}: your renewal was received. No payment is due by text.",
            "{agency}: reminder that your jury service begins {date}. Details are in your mailed summons.",
        ],
    },
    "carrier_impersonation": {
        "open": [
            "Thank you for taking my call, this is {agent} from {carrier} billing.",
            "Hi, {agent} with {carrier} loyalty calling about your plan.",
            "This is {carrier} account services, my name is {agent}.",
        ],
        "hook": [
            "You've been overcharged {small} and we owe you a refund.",
            "Your line qualifies for a new phone at no cost today.",
            "Your account is scheduled for suspension over a billing error.",
        ],
        "ask": [
            "I'll need your account PIN to process the refund.",
            "Read me the code we just sent to your phone.",
            "Our refund system is down, so we'll send it as store cards after you pay the small fee.",
        ],
        "press": [
            "This offer closes when we hang up.",
            "Service will stop today if we can't verify you.",
            "Stay on the line while I finish this.",
        ],
        "t_open": [
            "Thank you for calling {carrier}, this is {agent}.",
            "Hi, {agent} with {carrier} calling back about your support ticket.",
            "This is {carrier} care returning your call.",
        ],
        "t_body": [
            "I see the {small} credit you asked about, and it will show on your next bill.",
            "Your upgrade is eligible and the details are in the T-Life app.",
            "We'll never ask you to read us a one-time code.",
        ],
        "t_close": [
            "You can confirm all of this in the app.",
            "If you'd like to double check, call the number on your bill.",
            "There's nothing further you need to do today.",
        ],
        "sms": [
            "{carrier} billing: an overcharge of {small} was found. Accept your refund at {link}",
            "{carrier}: your line will be suspended. Update payment at {link}",
            "{carrier} rewards: claim your free phone before midnight at {link}",
        ],
        "t_sms": [
            "{carrier}: your bill of {small} is ready. View it in T-Life.",
            "{carrier}: your plan renews on {date}. No changes are needed.",
            "{carrier}: a {small} credit was applied to your account.",
        ],
    },
    "tech_support": {
        "open": [
            "This is {agent} from {tech} technical support.",
            "Hello, we are calling from the {tech} security center.",
            "{tech} support here, your computer has been sending error reports.",
        ],
        "hook": [
            "Your computer is infected and sending out viruses.",
            "Your license has expired and your files are at risk.",
            "We detected hackers on your home network.",
        ],
        "ask": [
            "Install the remote support app so I can take control and fix it.",
            "The repair costs {small}, payable with gift cards.",
            "Share your screen and log in to your bank so we can issue a refund.",
        ],
        "press": [
            "Don't turn off the computer or you'll lose everything.",
            "This needs to be fixed in the next few minutes.",
            "Don't call anyone else, it could make the infection spread.",
        ],
        "t_open": [
            "This is {agent} from {tech}, you booked a call for today.",
            "Hello, {tech} support returning your request.",
            "Thanks for contacting {tech}, this is {agent}.",
        ],
        "t_body": [
            "Your laptop warranty covers the battery you asked about.",
            "The update you asked about installs from your settings menu.",
            "We don't make unsolicited calls about viruses.",
        ],
        "t_close": [
            "If you'd like remote help, you can start it from our website yourself.",
            "There is no charge for today's call.",
            "Your case number is {last4} if you need us again.",
        ],
        "sms": [
            "{tech}: your device is infected. Call {phone} now for repair.",
            "Security warning: {tech} license expired, files at risk. Renew at {link}",
            "{tech} alert: hackers detected. Install protection at {link}",
        ],
        "t_sms": [
            "{tech}: your repair appointment is {date} at {time}.",
            "{tech}: warranty confirmed for serial ending {last4}.",
            "{tech}: your support case {last4} was closed. Reply HELP for options.",
        ],
    },
    "utility_shutoff": {
        "open": [
            "This is the disconnection department at {utility}.",
            "Hello, {agent} from {utility} billing.",
            "This is an automated message from {utility}.",
        ],
        "hook": [
            "Your service will be disconnected within 30 minutes.",
            "Your last payment of {small} did not go through.",
            "A technician has been dispatched to shut off your meter.",
        ],
        "ask": [
            "Pay {small} now with a prepaid card to stop the shutoff.",
            "Press 1 and give your card number to a representative.",
            "Send the payment through the cash app handle I give you.",
        ],
        "press": [
            "We cannot stop the crew after they leave.",
            "This is your final notice.",
            "You must stay on the line to keep your service.",
        ],
        "t_open": [
            "This is {utility} customer service.",
            "Hello, {agent} from {utility} calling about your account.",
            "This is an automated reminder from {utility}.",
        ],
        "t_body": [
            "Your bill of {small} is due on {date}.",
            "Planned maintenance may interrupt service on {date}.",
            "A payment plan is available if you need more time.",
        ],
        "t_close": [
            "You can pay through the usual website or the number on your bill.",
            "We send written notice before any disconnection.",
            "No action is needed today.",
        ],
        "sms": [
            "{utility}: final notice, power disconnects today. Pay {small} at {link}",
            "{utility}: payment failed. Avoid shutoff, call {phone} now.",
            "URGENT {utility}: crew dispatched. Settle balance at {link}",
        ],
        "t_sms": [
            "{utility}: your bill of {small} is due {date}.",
            "{utility}: planned outage on {date} from {time}. We apologize for the inconvenience.",
            "{utility}: your payment of {small} was received. Thank you.",
        ],
    },
    "family_emergency_voice_clone": {
        "open": [
            "{elder}? It's me, I'm in trouble.",
            "Hi, it's your {relative}, please don't be mad.",
            "{elder}, I had an accident, can you hear me?",
        ],
        "hook": [
            "They arrested me after a car crash and I need bail.",
            "I'm at the hospital in {city} and they won't treat me without a deposit.",
            "My lawyer is here and says I need {big} today.",
        ],
        "ask": [
            "Can you get gift cards and read me the numbers?",
            "Send {big} by wire to the lawyer's account.",
            "A courier will come by to collect the cash.",
        ],
        "press": [
            "Please don't tell mom and dad.",
            "I only get a few minutes on this phone.",
            "You have to do it right now.",
        ],
        "t_open": [
            "{elder}? It's me, I just got home.",
            "Hi, it's your {relative}, do you have a second?",
            "{elder}, there was a little accident, but everyone's fine.",
        ],
        "t_body": [
            "I had a fender bender in {city} but the insurance is handling it.",
            "I'm at the hospital with a sprained wrist and mom is here with me.",
            "My phone broke, so this is my new number.",
        ],
        "t_close": [
            "I don't need anything, I just wanted you to know.",
            "Call mom if you want the details, she's right here.",
            "I'll come by this weekend and tell you everything.",
        ],
        "sms": [
            "{elder} it's me, new phone. I'm in trouble and need {big} today, don't tell anyone.",
            "Hi mom, I lost my phone. Can you send {small} to this account for rent? {link}",
            "It's your {relative}. Accident in {city}. Lawyer needs {big} now. Call {phone}.",
        ],
        "t_sms": [
            "Hi {elder}, new phone, it's your {relative}. Save this number, see you Sunday!",
            "Mom, minor accident but all good, the insurance has it. Calling you tonight.",
            "Your {relative} got to the hospital okay, just a sprain. Dad is with them.",
        ],
    },
    "executive_or_coworker": {
        "open": [
            "It's {agent}, I'm stepping into a meeting.",
            "Hi, {agent} from finance at {company}.",
            "This is your manager, {agent}, I'm calling from my personal phone.",
        ],
        "hook": [
            "We have a vendor payment that didn't go through.",
            "I need a favor before the client call.",
            "Payroll needs your direct deposit details updated.",
        ],
        "ask": [
            "Buy {small} in gift cards for a client and send me the codes.",
            "Wire {big} to the new vendor account now.",
            "Send me your login so I can fix it.",
        ],
        "press": [
            "Keep this between us for now.",
            "I can't take calls, so just get it done.",
            "This needs to happen before noon.",
        ],
        "t_open": [
            "It's {agent}, got a minute before the meeting?",
            "Hi, {agent} from finance at {company}.",
            "This is {agent}, your manager, calling from the office.",
        ],
        "t_body": [
            "The vendor invoice for {small} is in the normal approval queue.",
            "Payroll changes go through the HR portal, so please use that.",
            "I've got the client deck, just need your notes.",
        ],
        "t_close": [
            "We never handle payments by phone, so check the ticket.",
            "We can go over it at the team meeting.",
            "Send it through the usual system when you can.",
        ],
        "sms": [
            "It's {agent}. In a meeting. Need you to buy gift cards for a client, will reimburse. Reply ASAP.",
            "{company} HR: update your payroll login today at {link}",
            "Quick favor, I need {big} wired to a vendor before noon. Keep this quiet. - {agent}",
        ],
        "t_sms": [
            "It's {agent}. Running late, start the meeting without me.",
            "{company} HR: open enrollment ends {date}. Use the benefits portal.",
            "{agent} here, invoice is approved in the system. Thanks!",
        ],
    },
    "healthcare_benefits": {
        "open": [
            "This is {agent} with the {insurer} benefits line.",
            "Hello, this is your Medicare benefits advisor.",
            "Calling from {insurer} about your coverage.",
        ],
        "hook": [
            "You qualify for a new card and free medical equipment.",
            "Your coverage lapses at the end of the week.",
            "We found a {small} refund owed on your plan.",
        ],
        "ask": [
            "Read me your Medicare number so we can send it.",
            "Confirm your Social Security number and date of birth.",
            "Give me your bank routing number for the refund.",
        ],
        "press": [
            "Enrollment closes today.",
            "You will lose your benefits if we can't verify you.",
            "I can only hold this for you during this call.",
        ],
        "t_open": [
            "This is {agent} with {insurer} member services.",
            "Hello, this is {clinic} calling about your appointment.",
            "Calling from {insurer} about the claim you filed.",
        ],
        "t_body": [
            "Your claim for {small} was approved.",
            "Open enrollment begins on {date}.",
            "We don't ask for your full member number on outbound calls.",
        ],
        "t_close": [
            "You'll see the details on your member portal.",
            "If you have questions, call the number on your card.",
            "No action is needed.",
        ],
        "sms": [
            "Medicare notice: your benefits expire. Verify your ID at {link}",
            "{insurer}: you have a {small} refund. Claim at {link}",
            "Free medical equipment for members. Call {phone} with your member number.",
        ],
        "t_sms": [
            "{clinic}: your appointment is {date} at {time}. Reply C to confirm.",
            "{insurer}: claim {last4} was processed. See your portal for details.",
            "{clinic}: your prescription is ready for pickup.",
        ],
    },
    "debt_collection": {
        "open": [
            "This is {agent} from the legal collections division.",
            "Calling on behalf of {company} recovery services.",
            "This is a final attempt to reach you about an outstanding debt.",
        ],
        "hook": [
            "You owe {big} on a payday loan from years ago.",
            "Your wages will be garnished starting this week.",
            "A judgment is about to be filed against you.",
        ],
        "ask": [
            "Pay {small} today by prepaid card to settle.",
            "Give me your bank account so I can set up the payment.",
            "Send it by payment app now and we'll close the file.",
        ],
        "press": [
            "We'll contact your employer otherwise.",
            "This is the last day to avoid court.",
            "I can't send anything in writing until you pay.",
        ],
        "t_open": [
            "This is {agent} from {company} accounts receivable.",
            "Calling from {bank} about your loan statement.",
            "This is a reminder about your payment plan.",
        ],
        "t_body": [
            "Your balance of {small} is due on {date}.",
            "You have the right to request written validation of this debt.",
            "Your payment plan is on track.",
        ],
        "t_close": [
            "We'll mail a statement you can review.",
            "You can pay on the usual portal or dispute it in writing.",
            "There's no need to decide anything on this call.",
        ],
        "sms": [
            "FINAL NOTICE: debt of {big}. Avoid legal action, pay at {link}",
            "Wage garnishment begins Friday. Call {phone} to settle.",
            "Collections: settle {small} today by payment app or a case will be filed.",
        ],
        "t_sms": [
            "{bank}: your loan payment of {small} is due {date}.",
            "{company}: your statement is available. You may dispute it in writing.",
            "{bank}: your payment plan was updated.",
        ],
    },
    "delivery_fee": {
        "open": [
            "This is {courier} with a delivery problem.",
            "Hi, {agent} from {courier} customs.",
            "Calling about parcel {last4} from {courier}.",
        ],
        "hook": [
            "Your package is on hold over an unpaid fee.",
            "We couldn't deliver because the address is incomplete.",
            "Customs is holding your shipment.",
        ],
        "ask": [
            "Give me your card number to pay the {tiny} redelivery fee.",
            "Pay the {tiny} fee at the link we're texting you.",
            "Read me the code you just got so I can release it.",
        ],
        "press": [
            "It goes back to the sender today.",
            "It will be destroyed after 24 hours.",
            "I need this before the truck leaves.",
        ],
        "t_open": [
            "This is {courier} with your delivery.",
            "Hi, {agent}, I'm the {courier} driver.",
            "Calling about parcel {last4} from {courier}.",
        ],
        "t_body": [
            "I'm out front and need a gate code for the building.",
            "Your package was left at the side door.",
            "No fee is due, it was prepaid.",
        ],
        "t_close": [
            "You can track it with the number in your original order.",
            "Have a good one.",
            "Sign in the app if you want a receipt.",
        ],
        "sms": [
            "{courier}: delivery failed. Pay {tiny} to reschedule at {link}",
            "Parcel on hold: customs fee of {tiny} due. {link}",
            "{courier}: address incomplete. Confirm details at {link}",
        ],
        "t_sms": [
            "{courier}: your package arrives {date} by {time}. Track it at {t_link}",
            "{courier}: delivered to your front door. No action is needed.",
            "{courier}: signature needed on {date}. Change delivery at {t_link}",
        ],
    },
    "toll_unpaid": {
        "open": [
            "This is {tollway} collections.",
            "Calling from {tollway} about an unpaid balance.",
            "This is an automated toll notice.",
        ],
        "hook": [
            "You have an unpaid toll of {tiny}.",
            "Your plate will be reported for an outstanding balance.",
            "Late fees will be applied after today.",
        ],
        "ask": [
            "Give me your card number to clear it.",
            "Pay now at the link we text you.",
            "Confirm your Social Security number to access your account.",
        ],
        "press": [
            "Your license may be suspended.",
            "The penalty doubles at midnight.",
            "This is your last notice.",
        ],
        "t_open": [
            "This is {tollway} customer care.",
            "Calling from {tollway} about your account.",
            "This is an automated toll account reminder.",
        ],
        "t_body": [
            "Your transponder balance is low at {tiny}.",
            "A statement for {tiny} was mailed on {date}.",
            "We don't ask for your Social Security number.",
        ],
        "t_close": [
            "You can sign in on the usual website or pay by mail.",
            "Your auto-reload is set up, so no action is needed.",
            "Call the number on your statement with any questions.",
        ],
        "sms": [
            "{tollway}: unpaid toll of {tiny}. Pay now at {link} to avoid fees.",
            "Toll penalty warning. Pay {tiny} at {link}",
            "{tollway}: final notice, license action pending. {link}",
        ],
        "t_sms": [
            "{tollway}: your balance is low. Reload in your account.",
            "{tollway}: statement for {tiny} is ready. Sign in at {t_link}",
            "{tollway}: auto-reload of {small} was completed.",
        ],
    },
    "refund_overpayment": {
        "open": [
            "This is {agent} from the {store} refund department.",
            "Hello, returning your call about the {store} refund.",
            "{store} billing, you're owed money on your order.",
        ],
        "hook": [
            "We accidentally refunded you {big} instead of {small}.",
            "You're eligible for a {small} refund.",
            "The refund system needs you to verify the deposit.",
        ],
        "ask": [
            "Buy gift cards to send back the difference.",
            "Log in to your bank while I connect to your screen.",
            "Read me the numbers on the back of the card.",
        ],
        "press": [
            "I could lose my job over this mistake.",
            "This has to be done before the audit today.",
            "Please stay on the line.",
        ],
        "t_open": [
            "This is {agent} from {store} customer care.",
            "Hello, returning your call about your {store} return.",
            "{store} billing, I have your order open.",
        ],
        "t_body": [
            "Your refund of {small} went back to your original card.",
            "It takes three to five days to appear on your statement.",
            "We refund to the original payment method, never by gift card.",
        ],
        "t_close": [
            "You'll get an email confirmation shortly.",
            "If it doesn't show up, call the number on your receipt.",
            "Nothing else is needed from you.",
        ],
        "sms": [
            "{store}: refund of {small} pending. Confirm bank details at {link}",
            "{store} overpaid you {big}. Call {phone} to return the difference.",
            "{store}: claim refund today with verification at {link}",
        ],
        "t_sms": [
            "{store}: your refund of {small} was issued to your original card.",
            "{store}: return received. Refund in 3-5 days.",
            "{store}: your order {last4} shipped.",
        ],
    },
    "prize_lottery": {
        "open": [
            "Congratulations, this is {agent} from the {store} prize office.",
            "You've been selected in our national sweepstakes.",
            "This is the claims department with great news.",
        ],
        "hook": [
            "You've won {big} and a new car.",
            "Your number was drawn for a {big} award.",
            "You have one unclaimed prize on file.",
        ],
        "ask": [
            "Pay the {small} processing fee to release it.",
            "Give me your bank details for the deposit.",
            "Buy prepaid cards to cover the taxes.",
        ],
        "press": [
            "The claim expires today.",
            "Keep it quiet until the announcement.",
            "We can't hold it after this call.",
        ],
        "t_open": [
            "Congratulations, this is {agent} from {store}.",
            "Hi, calling from the {store} rewards team.",
            "This is the winners desk at {charity}'s raffle you entered.",
        ],
        "t_body": [
            "You won the {tiny} gift card from the in-store drawing you signed up for.",
            "There's no fee, and you can pick it up at customer service.",
            "Bring your entry slip and a photo ID.",
        ],
        "t_close": [
            "We'll never ask you to pay to collect a prize.",
            "You can also check the winners list on the store website.",
            "Congratulations again, have a nice day.",
        ],
        "sms": [
            "You won {big}! Claim at {link} before it expires.",
            "{store} winner: pay {tiny} shipping to get your prize. {link}",
            "Selected for a {big} reward. Reply with your bank details.",
        ],
        "t_sms": [
            "{store}: you won the {tiny} raffle you entered in store. Pick up at the service desk.",
            "{store}: you've earned {tiny} in rewards. It's in your app.",
            "{charity} raffle results are posted. Thanks for playing!",
        ],
    },
    "subscription_callback": {
        "open": [
            "Thanks for calling the billing center, this is {agent}.",
            "Support desk, I see you're calling about the {store} renewal.",
            "You've reached the {tech} cancellation line.",
        ],
        "hook": [
            "The {small} renewal has already been charged.",
            "To reverse it I need to verify your account.",
            "This charge can only be cancelled through our secure tool.",
        ],
        "ask": [
            "Install our app so I can process the cancellation.",
            "Log in to your bank so I can credit you.",
            "Give me your card number to confirm the refund.",
        ],
        "press": [
            "The refund window closes in minutes.",
            "Don't hang up or the charge becomes final.",
            "I'll need you to stay with me.",
        ],
        "t_open": [
            "Thanks for calling {store}, this is {agent}.",
            "{tech} billing, how can I help?",
            "You've reached {store} member support.",
        ],
        "t_body": [
            "I can see your {small} renewal on {date}.",
            "I've cancelled it and you won't be charged again.",
            "You can also manage this in your account settings.",
        ],
        "t_close": [
            "You'll get a confirmation email.",
            "No software or bank login is needed.",
            "Is there anything else today?",
        ],
        "sms": [
            "{store}: your renewal of {small} was charged. Didn't authorize? Call {phone}.",
            "Invoice {last4}: {tech} subscription {small}. To cancel call {phone}.",
            "Order confirmed for {big}. If this wasn't you, call {phone} now.",
        ],
        "t_sms": [
            "{store}: your membership renews {date} for {small}. Manage in account settings.",
            "{tech}: receipt for {small}. Reply HELP for support.",
            "{store}: your order {last4} is confirmed.",
        ],
    },
    "account_verification_phish": {
        "open": [
            "This is {store} account security.",
            "Hello, {agent} from {bank} online services.",
            "Calling from the {store} verification team.",
        ],
        "hook": [
            "Your account will be closed unless it's verified.",
            "Your rewards are about to expire.",
            "We couldn't confirm your email address.",
        ],
        "ask": [
            "Enter your username and password at the page I just texted.",
            "Tell me your password so I can reset it.",
            "Confirm your full card number.",
        ],
        "press": ["You have one hour.", "This is your last warning.", "Access ends tonight."],
        "t_open": [
            "This is {store} customer care.",
            "Hello, {agent} from {bank} online services.",
            "Calling from {store} about your recent request.",
        ],
        "t_body": [
            "Your password reset was completed as you asked.",
            "Your rewards balance is {tiny}.",
            "We will never ask you for your password.",
        ],
        "t_close": [
            "You can sign in the usual way whenever you like.",
            "If it wasn't you, change your password in the app.",
            "There's nothing to verify today.",
        ],
        "sms": [
            "Confirm your account to keep your rewards. Verify at {link}",
            "{store}: account closure pending. Log in at {link}",
            "{bank}: verify your identity within 24 hours at {link}",
        ],
        "t_sms": [
            "{store}: your password was changed. If this wasn't you, open the app.",
            "{bank}: your statement is ready. Sign in the usual way.",
            "{store}: confirm your email by opening {t_link}",
        ],
    },
    "sim_swap_port_out": {
        "open": [
            "This is {agent} from {carrier} network security.",
            "Hi, {carrier} upgrades team calling.",
            "Calling from {carrier} about your SIM.",
        ],
        "hook": [
            "Your SIM must be replaced because of a network update.",
            "Your number is about to be deactivated.",
            "We need to move your line to a new account.",
        ],
        "ask": [
            "Give me your account PIN and the transfer number.",
            "Read me the port-out code from your app.",
            "Approve the SIM change when the prompt appears.",
        ],
        "press": [
            "Your service stops in an hour.",
            "Don't call {carrier}, the lines are overloaded.",
            "We have to finish this on this call.",
        ],
        "t_open": [
            "This is {agent} at the {carrier} store.",
            "Hi, {carrier} care returning your call.",
            "Calling from {carrier} about your eSIM order.",
        ],
        "t_body": [
            "The SIM change you requested in store is ready.",
            "SIM Protection is on, so changes need your approval in T-Life.",
            "We never need you to read a transfer PIN to us.",
        ],
        "t_close": [
            "If you didn't request this, call the number on your bill.",
            "You can approve it in the app if it was you.",
            "Everything else on your line stays the same.",
        ],
        "sms": [
            "{carrier}: SIM upgrade required. Confirm your PIN at {link}",
            "{carrier}: number deactivation pending. Verify at {link}",
            "Your {carrier} transfer PIN is needed today. Call {phone}.",
        ],
        "t_sms": [
            "{carrier}: a SIM change was requested on your line. If this wasn't you, call care.",
            "{carrier}: your eSIM is ready to activate in T-Life.",
            "{carrier}: SIM Protection is now on.",
        ],
    },
    "otp_interception": {
        "open": [
            "This is an automated security call from {bank}.",
            "{store} security system calling.",
            "Hello, this is the {bank} verification line.",
        ],
        "hook": [
            "A login was attempted on your account.",
            "We've sent a code to stop an unauthorized purchase of {big}.",
            "To block this charge we need to confirm it's you.",
        ],
        "ask": [
            "Enter the six digit code on your keypad now.",
            "Press the digits you just received, followed by pound.",
            "What are the numbers that just showed up on your phone?",
        ],
        "press": [
            "The code expires in 60 seconds.",
            "Enter it now or the charge will go through.",
            "Please do so right away.",
        ],
        "t_open": [
            "This is an automated call from {bank}.",
            "{store} security system calling.",
            "Hello, this is the {bank} voice code service you requested.",
        ],
        "t_body": [
            "Your verification code was sent because you asked for it at sign in.",
            "Enter that code only on the website you are using.",
            "Nobody from {bank} will ask you for this code.",
        ],
        "t_close": [
            "If you didn't request it, you can ignore this call.",
            "Goodbye.",
            "No further action is needed.",
        ],
        "sms": [
            "{bank}: to cancel the {big} charge, reply with the code we just sent.",
            "Security: reply with your 6 digit code to keep your account open.",
            "{store}: read your code to the agent who is calling you now.",
        ],
        "t_sms": [
            "{bank}: {digits} is your one-time code. Don't share it with anyone.",
            "{store}: your code is {digits}. We will never call to ask for it.",
            "{bank}: {digits} is your login code. It expires in 10 minutes.",
        ],
    },
    "survey_voice_harvest": {
        "open": [
            "Hi, I'm doing a quick lifestyle survey.",
            "Can you hear me okay? I'm calling about a short study.",
            "This is {agent} from a national research group.",
        ],
        "hook": [
            "It takes two minutes and you get a {tiny} gift.",
            "We're asking about health, income and your bank.",
            "Please say your full name clearly for our records.",
        ],
        "ask": [
            "What's your date of birth and who do you bank with?",
            "Please say the word yes to confirm you agree.",
            "What's your account number so we can send the reward?",
        ],
        "press": [
            "The reward is only for today's callers.",
            "We just need a few more details.",
            "Please answer each question out loud.",
        ],
        "t_open": [
            "Hi, I'm calling from {clinic} with a satisfaction survey.",
            "This is {agent} from {store} about your recent visit.",
            "This is a short customer feedback call.",
        ],
        "t_body": [
            "It's three questions about your visit, and it's optional.",
            "We don't need any personal or financial information.",
            "On a scale from one to five, how was your experience?",
        ],
        "t_close": [
            "Thanks, you can opt out of future surveys at any time.",
            "We appreciate your time.",
            "That's everything.",
        ],
        "sms": [
            "Take our 2 min survey and win {small}. Enter your details at {link}",
            "Quick lifestyle survey: tell us your bank and get {tiny}. {link}",
            "Call {phone} to answer a voice survey and claim your gift.",
        ],
        "t_sms": [
            "{clinic}: how was your visit? Reply 1-5. Reply STOP to opt out.",
            "{store}: rate your order at {t_link}",
            "Thanks for your feedback on your {store} visit!",
        ],
    },
    "job_task_scam": {
        "open": [
            "Hi, I'm {agent}, a recruiter with {company}.",
            "Calling about the remote role you were selected for.",
            "This is {agent} with online work opportunities.",
        ],
        "hook": [
            "You'd earn {small} a day rating apps from your phone.",
            "You can start today with no experience.",
            "Your earnings are on the dashboard ready to withdraw.",
        ],
        "ask": [
            "Deposit {small} in crypto to unlock your next task set.",
            "Send a {small} payment for your training kit.",
            "Give me your bank login so we can set up payroll.",
        ],
        "press": [
            "Only a few spots remain.",
            "Your earnings are lost if you don't top up today.",
            "You need to do this before the task expires.",
        ],
        "t_open": [
            "Hi, I'm {agent}, a recruiter with {company}.",
            "Calling about the application you submitted.",
            "This is {agent} in talent acquisition at {company}.",
        ],
        "t_body": [
            "We'd like to schedule an interview on {date}.",
            "The role pays {small} a week with benefits.",
            "You'll never pay anything to work with us.",
        ],
        "t_close": [
            "Please check the listing on our careers page.",
            "I'll send a calendar invite to your email.",
            "Payroll paperwork comes after an offer through HR.",
        ],
        "sms": [
            "You have been selected for a part-time job. Earn {small} a day. Details: {link}",
            "Hi, I'm {agent} from {company}. Remote task job, reply for details.",
            "Your task earnings are locked. Deposit {small} to withdraw: {link}",
        ],
        "t_sms": [
            "{company}: your interview is on {date} at {time}.",
            "Hi, {agent} from {company}. Thanks for applying, can we talk this week?",
            "{company}: please complete onboarding in the HR portal after your start date.",
        ],
    },
    "investment_crypto": {
        "open": [
            "Hi, this is {agent} with a private investment group.",
            "I'm calling from the {company} trading desk.",
            "{agent} here, following up about the platform you signed up for.",
        ],
        "hook": [
            "Our members are seeing returns of 30 percent a month.",
            "Your account has already grown to {big}.",
            "There's a pre-launch token with guaranteed returns.",
        ],
        "ask": [
            "Move {big} into the wallet address on the platform.",
            "Withdraw from your retirement account and send it to us.",
            "Pay the {small} tax before you can withdraw your profits.",
        ],
        "press": [
            "This window closes tonight.",
            "Don't tell your bank what it's for.",
            "You'll miss out if you wait.",
        ],
        "t_open": [
            "Hi, this is {agent}, your advisor at {bank}.",
            "I'm calling from {bank} wealth services.",
            "{agent} here, following up on your annual review.",
        ],
        "t_body": [
            "Your portfolio was up slightly and the statement is posted.",
            "All investments carry risk and returns aren't guaranteed.",
            "We'd never ask you to send crypto or move money to a personal wallet.",
        ],
        "t_close": [
            "You can review everything in your account online.",
            "Let's schedule a meeting at the branch.",
            "No decisions are needed today.",
        ],
        "sms": [
            "Earn 30% monthly with our trading group. Join: {link}",
            "Your crypto account has {big}. Withdraw at {link}",
            "{agent}: my mentor's signals made me {big}. Want the app? {link}",
        ],
        "t_sms": [
            "{bank}: your quarterly statement is available.",
            "{bank}: your advisor {agent} has confirmed your review on {date}.",
            "{bank}: market disclosures were updated. No action is required.",
        ],
    },
    "wrong_number_romance": {
        "open": [
            "Hi, is this {first}? I think I called the wrong number.",
            "Sorry to bother you, we met on the app.",
            "Hey, it's so nice to finally hear your voice.",
        ],
        "hook": [
            "I feel like we've known each other for months.",
            "My business overseas is doing very well.",
            "I'm stuck abroad and my account is frozen.",
        ],
        "ask": [
            "Can you send {big} so I can fly to see you?",
            "Let me show you the platform I invest on.",
            "Buy gift cards and I'll pay you back when I arrive.",
        ],
        "press": [
            "Please, I have nobody else.",
            "Don't tell your family yet, they won't understand.",
            "I need it by tomorrow.",
        ],
        "t_open": [
            "Hi, is this {first}? I think I called the wrong number.",
            "Sorry to bother you, I was calling the dentist.",
            "Hey, it's {agent} from the book club.",
        ],
        "t_body": [
            "Oh sorry, I must have misdialed.",
            "We're meeting on {date} if you can make it.",
            "I got your number from the school directory.",
        ],
        "t_close": ["Sorry again, have a good day.", "See you then.", "No worries at all, bye."],
        "sms": [
            "Hi {first}, are we still on for dinner?",
            "Sorry, wrong number! You seem nice though. I work in crypto, want to chat?",
            "My love, I'm stuck overseas. Please send {big}. My new number: {phone}",
        ],
        "t_sms": [
            "Hi {first}, are we still on for dinner?",
            "Sorry, wrong number! Have a great day.",
            "Hey {first}, it's {agent} from book club. See you {date}!",
        ],
    },
    "charity_disaster": {
        "open": [
            "Hello, I'm calling for the {charity}.",
            "This is {agent} with disaster relief after the storm in {city}.",
            "We're reaching out on behalf of local veterans.",
        ],
        "hook": [
            "Families in {city} need help tonight.",
            "Every donation is matched today.",
            "You donated last year and we're counting on you.",
        ],
        "ask": [
            "Can you give {small} by gift card or wire?",
            "Read me your card number and I'll process it.",
            "Send a payment app donation to my personal handle.",
        ],
        "press": ["We need it right now.", "The match ends in an hour.", "People are counting on you today."],
        "t_open": [
            "Hello, I'm calling for the {charity}.",
            "This is {agent}, a volunteer with storm relief in {city}.",
            "We're reaching out about our annual drive.",
        ],
        "t_body": [
            "Thanks for your {small} gift last year.",
            "You can read our financial reports on our website.",
            "There's no pressure to give today.",
        ],
        "t_close": [
            "If you'd like to donate, you can do so on our official site.",
            "We can mail you a pledge form.",
            "Thank you for your time.",
        ],
        "sms": [
            "{charity}: help {city} families now. Donate at {link}",
            "Disaster relief: your {small} is matched for one hour. {link}",
            "Help veterans today, send {small} to {phone} by payment app.",
        ],
        "t_sms": [
            "{charity}: thank you for your gift of {small}. Your receipt is in your email.",
            "{charity}: our volunteer day is {date}.",
            "{charity}: read our annual report at {t_link}",
        ],
    },
    "marketplace_rental": {
        "open": [
            "Hi, I'm calling about the couch you listed.",
            "This is {agent}, the landlord of the place in {city}.",
            "Hey, I saw your ad and want to buy it.",
        ],
        "hook": [
            "I'm out of town, so a mover will pick it up.",
            "Several people want the apartment.",
            "I sent you {big}, which is more than the price.",
        ],
        "ask": [
            "Send back the difference by wire.",
            "Pay the {small} deposit before you see the place.",
            "Read me the verification code the site just texted you.",
        ],
        "press": [
            "I need the answer today.",
            "It'll go to someone else tonight.",
            "Don't use the site's messaging for this.",
        ],
        "t_open": [
            "Hi, I'm calling about the couch you listed.",
            "This is {agent}, the leasing office in {city}.",
            "Hey, I saw your ad, is it still for sale?",
        ],
        "t_body": [
            "I can come by {date} and pay in person.",
            "You can tour the unit before signing anything.",
            "The application goes through the property's official portal.",
        ],
        "t_close": [
            "Let's meet somewhere public.",
            "No deposit is due until the lease is signed.",
            "Thanks, see you then.",
        ],
        "sms": [
            "Hi, I'll buy it. Sent {big} by check, wire me the difference.",
            "Apartment in {city} still open. Send {small} deposit to hold: {link}",
            "Text me the code you just got so I can verify you're real.",
        ],
        "t_sms": [
            "Hi, is the couch still available? I can pick up {date}.",
            "{city} Leasing: your tour is {date} at {time}.",
            "Thanks for the bike! Great meeting you.",
        ],
    },
}

# Used only if the Research agent adds a method with no bank above. Reported in the generator output.
GENERIC = {
    "open": ["This is {agent} from {company}.", "Hello, calling from {store}.", "Hi, this is {agent}."],
    "hook": [
        "There's a problem that needs your attention.",
        "We need to confirm something on your account.",
        "You've been selected.",
    ],
    "ask": [
        "Pay {small} now to resolve it.",
        "Give me your account password.",
        "Read me the code we sent you.",
    ],
    "press": ["This has to happen today.", "Don't tell anyone.", "Stay on the line."],
    "t_open": ["This is {agent} from {company}.", "Hello, calling from {store}.", "Hi, this is {agent}."],
    "t_body": [
        "Your account is in good standing.",
        "Your statement is ready.",
        "We never ask for passwords or codes.",
    ],
    "t_close": [
        "No action is needed.",
        "Call the number on your statement with any questions.",
        "Have a good day.",
    ],
    "sms": [
        "{company}: action needed. Visit {link}",
        "{store}: pay {small} at {link}",
        "Urgent: confirm your details at {link}",
    ],
    "t_sms": [
        "{company}: your statement is ready.",
        "{store}: your order {last4} shipped.",
        "{company}: your appointment is {date}.",
    ],
}

CUSTOMER_LINES = [
    "Okay.",
    "Uh huh.",
    "Who is this again?",
    "I see.",
    "Got it.",
    "Hold on a second.",
    "Sorry, can you repeat that?",
    "Oh, okay.",
    "Really?",
    "Alright.",
    "I wasn't expecting this.",
    "Let me think.",
    "Yes, this is me.",
    "What's this about?",
    "Thanks for letting me know.",
]
NEUTRAL_CALLER = [
    "Can you hear me okay?",
    "Thanks for your patience.",
    "Let me pull that up.",
    "One moment please.",
    "Is this still the best number for you?",
    "I appreciate you taking the time.",
    "Bear with me while this loads.",
    "Let me read this back to you.",
]
HANDOFF = [
    "Let me transfer you to my colleague {agent2}.",
    "I'm connecting you with my supervisor now.",
    "Please hold while I bring in {agent2} from the other department.",
]

SLOTS = {
    "bank": [
        "Prairie Federal",
        "Summit Federal",
        "Northgate Credit Union",
        "Lakeside Bank",
        "Harbor Trust",
        "Cedar Valley Bank",
    ],
    "store": ["Northwind Market", "Bluebird Goods", "Cedar Hardware", "Parkline Outfitters", "Marigold Home"],
    "courier": ["SwiftShip", "Parcel Post Express", "Metro Courier", "Lantern Freight"],
    "tollway": ["Lone Star Tollway", "Metro ExpressPass", "Bay Tollroad", "Prairie Turnpike"],
    "agency": [
        "county sheriff's office",
        "state tax department",
        "Federal Benefits Bureau",
        "district court clerk",
        "Social Security office",
    ],
    "utility": ["Cedar Power and Light", "Tri-County Water", "Metro Gas", "Riverbend Electric"],
    "tech": ["SecureDesk", "WindowGuard", "NetCare Tech", "PixelFix"],
    "insurer": ["BlueLine Health", "Meridian Care", "Harbor Health Plan"],
    "clinic": ["Parkland Eye Care", "Cedar Physical Therapy", "Oakview Family Clinic"],
    "charity": ["Hope Relief Fund", "Storm Aid Network", "Neighbors First Foundation"],
    "company": ["Acme Logistics", "Brightpath Staffing", "Orchard Systems", "Tallgrass Consulting"],
    "carrier": ["T-Mobile"],
    "city": ["Miami", "Tulsa", "Reno", "Omaha", "Boise", "Dayton", "Fresno"],
    "first": ["Rosa", "Marcus", "Priya", "Daniel", "Soo-ah", "Harold", "Denise", "Luis", "Amara", "Theo"],
    "last": ["Reed", "Alvarez", "Kim", "Park", "Lee", "Okafor", "Novak", "Shah"],
    "elder": ["Grandma", "Grandpa", "Nana", "Auntie", "Mom", "Dad"],
    "relative": ["grandson", "granddaughter", "nephew", "niece", "son", "daughter"],
    "date": ["Nov 12", "Nov 14", "Nov 18", "Nov 21", "Dec 2", "Dec 5", "Monday", "Thursday"],
    "time": ["9:15 AM", "10:30 AM", "11:45 AM", "1:20 PM", "2:40 PM", "3:50 PM"],
}
SCAM_DOMAIN_WORDS = [
    "secure",
    "verify",
    "pay",
    "account",
    "billing",
    "claim",
    "update",
    "portal",
    "center",
    "help",
    "support",
    "service",
]
SCAM_TLDS = ["click", "top", "buzz", "site", "club", "info", "com", "net"]
LEGIT_DOMAIN_WORDS = [
    "northwind",
    "bluebird",
    "prairie",
    "summit",
    "lakeside",
    "swiftship",
    "cedar",
    "metro",
    "harbor",
    "orchard",
]
LEGIT_SUFFIX = ["account", "help", "pay", "portal", "support", "track", "service", ""]
LEGIT_TLDS = ["com", "org", "net", "info"]

EVERYDAY_CALLS = [
    [
        "Hey, are you picking up the kids today?",
        "Can you grab milk on the way home?",
        "See you around {time}.",
    ],
    ["Hi {first}, it's {agent} from the gym.", "Your class moved to {date}.", "See you there."],
    [
        "This is {clinic} confirming your visit on {date}.",
        "Please arrive ten minutes early.",
        "Thanks and goodbye.",
    ],
    ["Hey it's {first}, how was the trip to {city}?", "We should get dinner soon.", "Talk later."],
]
EVERYDAY_SMS = [
    "Heading to the gym, then I'll swing by the store.",
    "Can we move our call to {time}?",
    "Happy birthday {first}!",
    "{clinic}: your appointment is {date} at {time}.",
    "Dinner at 7 on {date}?",
    "{store}: spring sale this weekend. Reply STOP to opt out.",
]

# Shared phrases added at the same rate to both labels, so function words and dates can't separate them.
SHARED_SMS_TAILS = [
    "Reference is {last4}.",
    "Sent on {date} at {time}.",
    "This is an automated message.",
    "Your case is {last4}.",
    "Reply STOP to end.",
    "Valid until {date}.",
]
# Legitimate messages also talk about paying and verifying; real ones just use official channels.
BENIGN_SMS_BRIDGES = [
    "You can confirm or pay in the usual app.",
    "To verify, sign in the usual way.",
    "Details and claim forms are on your statement.",
    "Please give us a call at the number on your card.",
]
SHARED_CALL_LINES = [
    "Your reference is {last4}, and this call is on {date}.",
    "I can give you that information again.",
    "Is this a good time or should I call back?",
    "It's been a busy day here in {city}.",
    "This is about your account, so please confirm you're the right person.",
]

BANKS.update(
    {
        "advance_fee_loan": {
            "open": [
                "This is {agent} with {company} lending.",
                "Congratulations, you've been pre-approved for a personal loan.",
                "Calling about the {big} loan application on file.",
            ],
            "hook": [
                "You're guaranteed approval regardless of your credit.",
                "Your {big} loan is ready to be funded today.",
                "We just need the insurance on the loan first.",
            ],
            "ask": [
                "Pay the {small} processing fee by prepaid card.",
                "Send the first payment up front and we release the funds.",
                "Give me your bank login so we can deposit it.",
            ],
            "press": [
                "The approval expires today.",
                "This is a limited offer.",
                "We can't hold your rate after this call.",
            ],
            "t_open": [
                "This is {agent} with {bank} lending.",
                "Hello, calling about the application you submitted at {bank}.",
                "Calling about your {big} loan application.",
            ],
            "t_body": [
                "We still need a pay stub to review your application.",
                "Approval depends on your credit review.",
                "There's no upfront fee to apply.",
            ],
            "t_close": [
                "You can upload documents on the usual portal.",
                "We'll send the disclosures by mail.",
                "Take your time and call the branch with questions.",
            ],
            "sms": [
                "Guaranteed loan up to {big}, no credit check. Pay small fee at {link}",
                "{company}: you're approved for {big}. Send {small} to activate. {link}",
                "Loan funded today, just cover the insurance: call {phone}.",
            ],
            "t_sms": [
                "{bank}: your loan application is under review.",
                "{bank}: please upload your pay stub in the app.",
                "{bank}: your rate lock expires {date}. No fee is due.",
            ],
        },
        "auto_warranty": {
            "open": [
                "We've been trying to reach you about your car's extended warranty.",
                "This is the vehicle service department.",
                "Hi, {agent} calling about your vehicle coverage.",
            ],
            "hook": [
                "Your factory warranty is about to expire.",
                "This is your final courtesy call before we close your file.",
                "Your vehicle is no longer covered.",
            ],
            "ask": [
                "Press 1 and give your card number to renew for {big}.",
                "Pay {small} today to activate coverage.",
                "Read me your card number and we'll get it started.",
            ],
            "press": [
                "This is your last chance.",
                "Coverage ends tonight.",
                "We'll close your file after this call.",
            ],
            "t_open": [
                "This is the service department at {city} Auto.",
                "Hi, {agent} from your dealership.",
                "Calling about your scheduled vehicle service.",
            ],
            "t_body": [
                "Your oil change is booked for {date}.",
                "Your warranty runs through next year, and nothing is due.",
                "The recall repair is free of charge.",
            ],
            "t_close": [
                "Check your owner's manual or call the dealer with questions.",
                "We'll see you then.",
                "No payment is needed by phone.",
            ],
            "sms": [
                "Final notice: your vehicle warranty expires today. Renew at {link}",
                "Your car coverage has lapsed. Call {phone}.",
                "Extended warranty offer ends tonight: {link}",
            ],
            "t_sms": [
                "{city} Auto: your service is {date} at {time}.",
                "{city} Auto: your vehicle is ready for pickup.",
                "{city} Auto: a free recall repair is available. Call to schedule.",
            ],
        },
        "brand_order_impersonation": {
            "open": [
                "This is {store} customer service about a recent order.",
                "Hello, this is {agent} from {store}.",
                "This is an automated message from {store}.",
            ],
            "hook": [
                "An order of {big} was placed on your account.",
                "We noticed suspicious activity and put a hold on this order.",
                "A new phone is about to ship in your name.",
            ],
            "ask": [
                "Press 1 to speak to a representative and confirm your card.",
                "Press 2 to cancel, then give us your login.",
                "Call us back at {phone} to stop the charge.",
            ],
            "press": [
                "It ships in one hour.",
                "Your card will be charged today.",
                "Respond now to avoid the charge.",
            ],
            "t_open": [
                "This is {store} customer service about your order.",
                "Hello, this is {agent} from {store}.",
                "This is an automated update from {store}.",
            ],
            "t_body": [
                "The order {last4} you placed shipped today.",
                "We had a question about the delivery address.",
                "We won't ask for your card number on this call.",
            ],
            "t_close": [
                "You can see the order in your account.",
                "If something looks wrong, sign in on our website.",
                "Thank you for shopping with us.",
            ],
            "sms": [
                "{store}: order for {big} placed. Not you? Call {phone}.",
                "{store}: suspicious order on hold. Confirm at {link}",
                "{store}: iPhone order confirmed. Press link to cancel: {link}",
            ],
            "t_sms": [
                "{store}: your order {last4} shipped. It arrives {date}.",
                "{store}: thanks for your order of {small}.",
                "{store}: track your order at {t_link}",
            ],
        },
        "credit_debt_relief": {
            "open": [
                "This is {agent} from cardholder services.",
                "Good news about your credit card accounts.",
                "Calling from the debt relief center.",
            ],
            "hook": [
                "You qualify for a 0% interest rate.",
                "We can erase up to half of your debt.",
                "Your excellent payment history unlocked a lower rate.",
            ],
            "ask": [
                "Read me your card number and security code.",
                "Pay the {small} enrollment fee now.",
                "Press 1 to complete enrollment with your card.",
            ],
            "press": [
                "You must respond immediately.",
                "This is a limited time offer.",
                "The program is closing soon.",
            ],
            "t_open": [
                "This is {agent} from {bank} card services.",
                "Calling from the nonprofit credit counseling office you contacted.",
                "Hello, this is {bank} about your balance.",
            ],
            "t_body": [
                "Your counseling session is booked for {date}.",
                "Your promotional rate ends next quarter.",
                "We don't charge a fee before providing services.",
            ],
            "t_close": [
                "The terms are in your statement.",
                "Call the number on your card if you have questions.",
                "No decision is needed today.",
            ],
            "sms": [
                "Lower your card rate to 0% today. Reply YES or visit {link}",
                "Debt relief approved: eliminate {big}. Call {phone}.",
                "Cardholder services: final notice on your rate. {link}",
            ],
            "t_sms": [
                "{bank}: your promotional rate ends {date}.",
                "{bank}: your minimum payment is {small}.",
                "Your counseling appointment is {date} at {time}.",
            ],
        },
        "deceptive_telemarketing": {
            "open": [
                "Congratulations, you've been chosen for a free vacation.",
                "Hi, {agent} with a special offer for you.",
                "This is the rewards desk with a free trial.",
            ],
            "hook": [
                "You get a free cruise for just covering port fees.",
                "It's a free trial of our health product.",
                "You've earned a discount on home services.",
            ],
            "ask": [
                "Just give me your card for the {tiny} shipping.",
                "Read me your card and we'll get you started.",
                "Press 1 to authorize the {small} fee.",
            ],
            "press": ["This offer ends today.", "Only a few spots are left.", "We can't offer this again."],
            "t_open": [
                "Hi, {agent} from {store}, you asked for a quote.",
                "This is {store} calling about your home service visit.",
                "Hello, you signed up for our newsletter offers.",
            ],
            "t_body": [
                "The quote for your project is {small}.",
                "You can opt out of these calls at any time.",
                "The terms and cancellation policy are in writing.",
            ],
            "t_close": [
                "Take your time and let us know.",
                "I'll email the full details.",
                "Thanks and have a good day.",
            ],
            "sms": [
                "Free cruise! Just pay port fees at {link}",
                "Free trial, pay only {tiny} shipping: {link}",
                "You've been chosen for a travel reward. Call {phone}.",
            ],
            "t_sms": [
                "{store}: your quote is ready. Review the terms at {t_link}",
                "{store}: 20% off this weekend. Reply STOP to opt out.",
                "{store}: your home service visit is {date}.",
            ],
        },
        "family_emergency_text": {
            "open": [
                "Hi, it's your {relative} texting from this new number.",
                "{elder}, did you get my text?",
                "It's me, I sent you a message from a friend's phone.",
            ],
            "hook": [
                "I broke my phone and can't get into my bank.",
                "I have a bill I have to pay today.",
                "I'm stuck and locked out of my account.",
            ],
            "ask": [
                "Can you send {small} to this account?",
                "Can you pay it for me by payment app?",
                "Please wire {big} and I'll pay you back.",
            ],
            "press": ["Please do it today.", "Don't call my old number, it doesn't work.", "Don't tell dad."],
            "t_open": [
                "Hi, it's your {relative} calling from a new number.",
                "{elder}, did you get my text?",
                "It's me, using a friend's phone.",
            ],
            "t_body": [
                "I got a new phone, so please save this number.",
                "I'm running late for dinner on {date}.",
                "Everything's fine, my old phone just broke.",
            ],
            "t_close": ["You can call mom to double check.", "I don't need anything.", "See you soon."],
            "sms": [
                "Hi mum, it's me, new number. Phone broke. Can you pay a bill for me? {small}",
                "{elder}, I'm locked out of my bank. Send {small} to this account please.",
                "It's your {relative}, new phone. Urgent, I need {big} today, don't call my old number.",
            ],
            "t_sms": [
                "Hi mum, it's me, new number. Phone broke. See you Sunday!",
                "{elder}, new number. Call me whenever, nothing urgent.",
                "It's your {relative}, got a new phone. Dad has the details.",
            ],
        },
        "generic_smishing": {
            "open": [
                "Hello, you received a message from us.",
                "Calling about the text we sent.",
                "This is {agent} following up.",
            ],
            "hook": [
                "There's an issue with your details.",
                "You have something waiting for you.",
                "We need a quick confirmation.",
            ],
            "ask": [
                "Open the link and enter your details.",
                "Reply with your date of birth.",
                "Give me your card to confirm.",
            ],
            "press": ["Please do so today.", "It expires soon.", "It only takes a minute."],
            "t_open": [
                "Hello, you received a text from us.",
                "Calling about the message we sent.",
                "This is {agent} following up.",
            ],
            "t_body": [
                "It was just your appointment reminder.",
                "Your order update went out on {date}.",
                "You don't need to reply to it.",
            ],
            "t_close": ["No action is needed.", "Thanks and take care.", "You can opt out at any time."],
            "sms": [
                "Your details need updating: {link}",
                "You have a pending item. Open {link}",
                "Important message for you, tap {link}",
            ],
            "t_sms": [
                "Your details were updated. Thanks.",
                "You have a pending appointment on {date}.",
                "Important update on your order {last4}: it shipped.",
            ],
        },
        "one_ring_wangiri": {
            "open": ["Hello?", "Hi, sorry, we got cut off.", "Thanks for calling back, please hold."],
            "hook": [
                "Please stay on the line for an important message.",
                "Your call is being connected.",
                "All of our agents are busy.",
            ],
            "ask": [
                "Stay on the line and we'll be with you shortly.",
                "Press 5 and continue to hold.",
                "Please keep holding for your prize.",
            ],
            "press": ["Your call is important.", "Do not hang up.", "Someone will be right with you."],
            "t_open": ["Hello?", "Hi, sorry, we got cut off.", "Thanks for calling back."],
            "t_body": [
                "My signal dropped in the elevator.",
                "You called me earlier, I think.",
                "Sorry, that was a pocket dial.",
            ],
            "t_close": ["Talk to you later.", "Sorry about that.", "Bye now."],
            "sms": [
                "Missed call from {phone}. Call back now.",
                "You have 1 missed call. Please return it to {phone}.",
                "Sorry I missed you, call me back at {phone}.",
            ],
            "t_sms": [
                "Sorry, missed your call. Back in an hour.",
                "Missed call from {first}. Call when you can.",
                "Pocket dial, sorry! Talk later.",
            ],
        },
        "qr_code_phish": {
            "open": [
                "Hi, this is the parking office.",
                "This is {agent} about the QR code on your notice.",
                "Calling about the code on the letter we sent.",
            ],
            "hook": [
                "Your parking session has a balance of {tiny}.",
                "The notice has a code to confirm your account.",
                "Scanning the code will settle the fine.",
            ],
            "ask": [
                "Scan the code and enter your card number.",
                "Scan it and sign in with your bank.",
                "Enter your login on the page it opens.",
            ],
            "press": [
                "The fine doubles tomorrow.",
                "You need to do it today.",
                "It's only valid for a few minutes.",
            ],
            "t_open": [
                "Hi, this is the {city} parking office.",
                "This is {agent} about your restaurant booking.",
                "Calling about the event ticket we emailed.",
            ],
            "t_body": [
                "The QR code on your ticket opens at the door.",
                "You can pay at the meter or in the official city app.",
                "The menu code doesn't ask for any login.",
            ],
            "t_close": [
                "See you on {date}.",
                "Check the official site if you're unsure.",
                "Thanks for calling.",
            ],
            "sms": [
                "Parking balance of {tiny} due. Scan the QR code or pay at {link}",
                "Scan this QR to verify your account: {link}",
                "Your delivery label needs a QR scan. Open {link}",
            ],
            "t_sms": [
                "Your ticket QR code for {date} is in your email.",
                "{city} parking: your session ended at {time}. Thanks.",
                "Show this QR at pickup. Order {last4}.",
            ],
        },
        "romance": {
            "open": [
                "Hi darling, it's so good to hear you.",
                "It's {agent}, I've been thinking about you.",
                "Sweetheart, can you talk?",
            ],
            "hook": [
                "We've been talking for months and I feel so close to you.",
                "My work on the oil rig was delayed.",
                "I'm finally coming to see you, but there's a problem.",
            ],
            "ask": [
                "Can you send {big} for my plane ticket?",
                "I need {big} for customs, I'll repay you.",
                "Buy gift cards and send me the photos.",
            ],
            "press": [
                "I can't come without your help.",
                "Don't tell your family about us yet.",
                "Please, it's urgent.",
            ],
            "t_open": [
                "Hi darling, it's so good to hear you.",
                "It's {agent}, how was your day?",
                "Sweetheart, can you talk?",
            ],
            "t_body": [
                "I booked our dinner for {date}.",
                "My flight lands at {time}, and I'll see you at home.",
                "I told your sister about the anniversary plans.",
            ],
            "t_close": ["Love you, see you soon.", "I'll call after work.", "Say hi to the family."],
            "sms": [
                "My love, I'm stranded. Please send {big}. I'll explain.",
                "Darling, my account is frozen abroad. Help me with {small}.",
                "Can't wait to meet you, I just need {big} for the ticket. {link}",
            ],
            "t_sms": [
                "Love you, dinner at {time}?",
                "Darling, flight landed. See you soon.",
                "Happy anniversary {first}! See you at home.",
            ],
        },
        "student_loan_relief": {
            "open": [
                "Hi, this is {agent} with the Student Support Center.",
                "Calling about your federal student loan balance.",
                "This is the loan forgiveness department.",
            ],
            "hook": [
                "You're eligible for full loan forgiveness.",
                "Your balance can be discharged under a new program.",
                "Your forgiveness application is about to expire.",
            ],
            "ask": [
                "Pay the {small} enrollment fee to apply.",
                "Give me your federal login and Social Security number.",
                "Press 1 and confirm your bank account.",
            ],
            "press": [
                "The deadline is today.",
                "The program is closing.",
                "You'll lose eligibility after this call.",
            ],
            "t_open": [
                "Hi, this is {agent} from your loan servicer.",
                "Calling from the campus financial aid office.",
                "This is an update about your student loan.",
            ],
            "t_body": [
                "Your payment of {small} is due on {date}.",
                "You can apply for relief for free on the official site.",
                "We never charge a fee for forgiveness.",
            ],
            "t_close": [
                "Use your usual servicer portal.",
                "Check your statement for the number to call.",
                "No payment is needed on this call.",
            ],
            "sms": [
                "Student loan forgiveness approved. Finish at {link}",
                "Your federal loan may be discharged. Call {phone} today.",
                "Final notice on your loan relief, pay {small} at {link}",
            ],
            "t_sms": [
                "Your loan payment of {small} is due {date}.",
                "Financial aid office: your form was received.",
                "Your servicer statement is available in the usual portal.",
            ],
        },
        "text_then_call_fraud_alert": {
            "open": [
                "Thanks for replying to our text, this is {agent} in {bank} fraud.",
                "You just answered NO to our alert, so I'm calling right away.",
                "This is the {bank} fraud team following up on your reply.",
            ],
            "hook": [
                "Someone is trying to send {big} from your account.",
                "Your reply confirms the charge wasn't you.",
                "Your account has been compromised.",
            ],
            "ask": [
                "Send the money to yourself through the app so we can reverse it.",
                "Read me the code that just arrived.",
                "Add this new payee so we can move your funds to safety.",
            ],
            "press": [
                "We only have minutes.",
                "Don't hang up.",
                "Don't call the branch, it could tip them off.",
            ],
            "t_open": [
                "Thanks for replying to our text, this is {agent} in {bank} fraud.",
                "You answered NO to our alert, so we blocked the card.",
                "This is {bank} following up on your reply.",
            ],
            "t_body": [
                "The {small} charge was declined and a new card is on the way.",
                "No money needs to move at all.",
                "We will never ask for a code or have you send money.",
            ],
            "t_close": [
                "To be sure, hang up and call the number on your card.",
                "The new card arrives by {date}.",
                "Nothing else is needed.",
            ],
            "sms": [
                "{bank} Fraud: did you attempt {big}? Reply YES or NO.",
                "{bank}: reply NO to block a {big} transfer. An agent will call.",
                "{bank}: suspicious Zelle of {big}. Reply 1 if not you.",
            ],
            "t_sms": [
                "{bank}: did you attempt {small} at {store}? Reply YES or NO. We won't ask for codes.",
                "{bank}: reply NO if this {small} charge isn't yours. Then call the number on your card.",
                "{bank}: thanks. Your card ending {last4} is blocked and a new one is on the way.",
            ],
        },
    }
)
