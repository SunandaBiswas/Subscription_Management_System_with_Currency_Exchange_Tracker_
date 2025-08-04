from celery import shared_task
import requests
from .models import ExchangeRateLog

@shared_task
def fetch_usd_bdt_rate():
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        rate = data.get('rates', {}).get('BDT')
        if rate:
            ExchangeRateLog.objects.create(
                base_currency='USD',
                target_currency='BDT',
                rate=rate
            )
