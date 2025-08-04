from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db import transaction
from .models import Plan, Subscription
from .serializers import SubscriptionSerializer
from django.utils import timezone
from datetime import timedelta

# POST /api/subscribe/
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def subscribe(request):
    plan_id = request.data.get('plan_id')
    if not plan_id:
        return Response({'error': 'plan_id is required'}, status=400)
    try:
        plan = Plan.objects.get(pk=plan_id)
    except Plan.DoesNotExist:
        return Response({'error': 'Plan not found'}, status=404)
    with transaction.atomic():
        start_date = timezone.now().date()
        end_date = start_date + timedelta(days=plan.duration_days)
        subscription = Subscription.objects.create(
            user=request.user,
            plan=plan,
            start_date=start_date,
            end_date=end_date,
            status='active'
        )
        serializer = SubscriptionSerializer(subscription)
        return Response({'success': True, 'subscription': serializer.data})

# GET /api/subscriptions/
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_subscriptions(request):
    subscriptions = Subscription.objects.filter(user=request.user)
    serializer = SubscriptionSerializer(subscriptions, many=True)
    return Response({'subscriptions': serializer.data})

# POST /api/cancel/
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_subscription(request):
    sub_id = request.data.get('subscription_id')
    if not sub_id:
        return Response({'error': 'subscription_id is required'}, status=400)
    try:
        subscription = Subscription.objects.get(id=sub_id, user=request.user)
        subscription.status = 'cancelled'
        subscription.save()
        return Response({'success': True, 'message': 'Subscription cancelled.'})
    except Subscription.DoesNotExist:
        return Response({'success': False, 'message': 'Subscription not found.'}, status=404)

import requests
from .models import ExchangeRateLog

# GET /api/exchange-rate/?base=USD&target=BDT
@api_view(['GET'])
def exchange_rate(request):
    base = request.GET.get('base', 'USD')
    target = request.GET.get('target', 'BDT')
    url = f"https://open.er-api.com/v6/latest/{base}"
    resp = requests.get(url)
    if resp.status_code == 200:
        rate = resp.json().get('rates', {}).get(target)
        if rate:
            ExchangeRateLog.objects.create(
                base_currency=base,
                target_currency=target,
                rate=rate
            )
            return Response({'base': base, 'target': target, 'rate': rate})
        else:
            return Response({'error': f'No rate found for {target}'}, status=404)
    else:
        return Response({'error': 'Failed to fetch exchange rates'}, status=502)


from django.contrib.auth.models import User
from django.shortcuts import render

def all_subscriptions(request):
    users = User.objects.all().prefetch_related('subscription_set__plan')
    data = []
    for user in users:
        for sub in user.subscription_set.all():
            data.append({
                'username': user.username,
                'plan': sub.plan.name,
                'start_date': sub.start_date,
                'end_date': sub.end_date,
                'status': sub.status,
            })
    return render(request, 'subscriptions/all_subscriptions.html', {'data': data})
