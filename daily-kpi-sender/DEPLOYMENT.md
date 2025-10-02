# Daily KPI WhatsApp Sender - Production Deployment Guide

## 🚀 Production Deployment Steps

### 1. Environment Setup
Your project is located at: `/Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender`

### 2. Crontab Configuration

#### Add to Crontab:
```bash
crontab -e
```

#### Add this line for daily automation at 8 AM Eastern:
```bash
# Daily KPI reports at 8 AM Eastern for Happy Aging
0 8 * * * cd /Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender && /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 send_daily_kpis.py >> cron.log 2>&1
```

### 3. Alternative Crontab Options

#### Option A: With full path logging
```bash
# Daily KPI reports at 8 AM Eastern for Happy Aging
0 8 * * * cd /Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender && /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 send_daily_kpis.py >> /Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender/cron.log 2>&1
```

#### Option B: With email notifications on failure
```bash
# Daily KPI reports at 8 AM Eastern for Happy Aging
0 8 * * * cd /Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender && /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 send_daily_kpis.py >> cron.log 2>&1 || echo "KPI automation failed on $(date)" | mail -s "KPI Alert" your-email@example.com
```

### 4. Verification Commands

#### Check crontab is installed:
```bash
crontab -l
```

#### Test the automation manually:
```bash
cd /Users/lucasmikie/Documents/FastBrands/Livera/daily-kpi-sender
python3 send_daily_kpis.py --run-now
```

#### Check logs:
```bash
tail -f cron.log
tail -f kpi_sender.log
```

### 5. Production Configuration

#### Ensure .env file is properly configured:
```bash
# Triple Whale Configuration
TRIPLEWHALE_API_KEY=c7d5b57d-50b7-4391-afdc-95f943100802
TRIPLEWHALE_ACCOUNT_ID=shop-happy-aging.myshopify.com
TRIPLEWHALE_BASE_URL=https://api.triplewhale.com/api

# WhatsApp Configuration (UltraMsg)
WHATSAPP_PROVIDER=unofficial
ULTRAMSG_INSTANCE_ID=instance143954
ULTRAMSG_TOKEN=q5e7bqgu1dpe6alr
WHATSAPP_GROUP_ID=Kx2uhJALZdrDyb37Wj54PS

# Production mode (disable mock)
WHATSAPP_MOCK_MODE=false
```

### 6. Monitoring & Maintenance

#### Check automation status:
```bash
# View recent cron logs
tail -20 cron.log

# View application logs
tail -20 kpi_sender.log

# Check state files
ls -la .state/
```

#### Manual operations:
```bash
# Force resend today's KPIs
python3 send_daily_kpis.py --force --run-now

# Process specific date
python3 send_daily_kpis.py --date 2025-09-20 --run-now

# Test with mock mode
python3 send_daily_kpis.py --mock --run-now
```

### 7. Troubleshooting

#### Common issues:
- **Permission denied**: Ensure Python path is correct
- **Module not found**: Run `pip3 install -r requirements.txt`
- **Environment variables**: Verify `.env` file exists and is readable
- **WhatsApp API errors**: Check UltraMsg credentials and group ID

#### Log locations:
- **Cron output**: `cron.log`
- **Application logs**: `kpi_sender.log`
- **State tracking**: `.state/` directory

### 8. Security Notes

- Keep `.env` file secure and never commit to version control
- Regularly rotate API keys
- Monitor logs for any suspicious activity
- Use proper file permissions (600 for .env)

---

## ✅ Deployment Checklist

- [ ] Environment variables configured in `.env`
- [ ] Dependencies installed (`pip3 install -r requirements.txt`)
- [ ] Crontab entry added
- [ ] Manual test run successful
- [ ] Log files being created
- [ ] WhatsApp integration tested
- [ ] Monitoring setup in place

**Your Daily KPI WhatsApp Sender is now production-ready! 🎉**

