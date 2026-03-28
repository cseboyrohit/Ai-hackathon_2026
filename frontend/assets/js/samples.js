// Sample emails for demo
const SAMPLES = {
  urgent: {
    from: 'ceo@acmecorp.com',
    subject: 'URGENT: Production server is DOWN',
    body: 'Our production server has been down for the last 30 minutes. Customers cannot access the platform. We are losing $10,000 per minute. This is a CRITICAL emergency. Please fix this IMMEDIATELY. I need an update ASAP!'
  },
  support: {
    from: 'rahul.verma@gmail.com',
    subject: 'Cannot login to my account - need help',
    body: 'Hi support team, I have been trying to login to my account since yesterday but it keeps showing "Invalid credentials" error. I have already reset my password 3 times but the problem continues. My account email is rahul.verma@gmail.com. Please help me resolve this issue as soon as possible.'
  },
  normal: {
    from: 'hr@company.com',
    subject: 'Team lunch this Friday - please confirm',
    body: 'Hi everyone, Just a reminder that we have our monthly team lunch this Friday at 1 PM at The Grand Hotel restaurant. Please confirm your attendance by Thursday evening so we can make the reservation. Looking forward to seeing everyone there!'
  },
  spam: {
    from: 'noreply@lucky-winner999.net',
    subject: 'CONGRATULATIONS!! You have WON $5,000,000 !!!',
    body: 'DEAR LUCKY WINNER!!! You have been SELECTED as our GRAND PRIZE winner for this month! You have won FIVE MILLION DOLLARS!!! Click here NOW to claim your prize!!! This offer expires in 24 HOURS. Act FAST!!! Limited time offer. 100% GUARANTEED. NO RISK. Click below NOW!!!'
  },
  hindi: {
    from: 'priya.sharma@gmail.com',
    subject: 'Mera account band ho gaya - jaldi madad karo',
    body: 'Namaste, mera account subah se band ho gaya hai. Main login karne ki koshish kar rahi hoon lekin error aa raha hai. Bahut pareshaan hoon kyunki mujhe aaj important kaam karna tha. Kripya jaldi se help karein. Ye mere liye bahut urgent hai. Dhanyawad.'
  }
};

function loadSample(type) {
  const s = SAMPLES[type];
  document.getElementById('email-from').value = s.from;
  document.getElementById('email-subject').value = s.subject;
  document.getElementById('email-body').value = s.body;
}
