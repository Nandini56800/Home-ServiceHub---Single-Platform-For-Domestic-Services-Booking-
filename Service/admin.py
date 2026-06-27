from django.db import models
from django.contrib import admin
from django import forms  # ✅ Add this
from django.db.models import Count, Sum, Avg, Q
from .models import (
    servicedetails, userdetails, userservicerequest,
    assignworkersdetails, assignworktable, feedback
)

# Service Details Admin
@admin.register(servicedetails)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'servicename', 'servicetype', 'servicedescription', 'servicecharges')  # ✅ fixed typo

    # ✅ Override IntegerField to show normal text input instead of spinner
    formfield_overrides = {
        models.IntegerField: {'widget': forms.TextInput(attrs={'type': 'text'})},
    }

# User Details Admin
@admin.register(userdetails)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'userfullname', 'usergender', 'userdob', 'useraddress', 'useremail', 'usercontactnumber')

# Service Request Admin
@admin.register(userservicerequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'serviceid', 'userid', 'requestdate', 'requeststatus')

# Assign Workers Admin with computed stats
@admin.register(assignworkersdetails)
class AssignWorkersAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'workersname', 'workersdob', 'workersexperience',
        'servicetype', 'location', 'workerscontactnumber',
        'total_completed_works', 'average_rating', 'total_paid_amount'
    )

    def total_completed_works(self, obj):
        try:
            return assignworktable.objects.filter(
                servicerequestid__wid=obj,
                assignstatus__iexact='Completed'
            ).count()
        except Exception as e:
            print("Completed works error:", e)
            return "Error"

    def average_rating(self, obj):
        try:
            avg = feedback.objects.filter(
                work__servicerequestid__wid=obj
            ).aggregate(avg=Avg('rating'))['avg']
            return round(avg, 2) if avg else "No Ratings"
        except Exception as e:
            print("Rating error:", e)
            return "Error"

    def total_paid_amount(self, obj):
        try:
            works = assignworktable.objects.filter(
                servicerequestid__wid=obj,
                payment_status__iexact='Paid'
            )
            total = 0.0
            for w in works:
                try:
                   total += float(w.totalamount)
                except:
                    continue  # skip invalid amounts
            return f"₹{total}" if total else "₹0"
        except Exception as e:
            print("Total paid error:", e)
            return "₹0"

# Assign Work Table Admin (optional)
@admin.register(assignworktable)
class AssignWorkAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'servicerequestid', 'assignstatus', 'workdescription',
        'totalamount', 'completeddate', 'workdoneby', 'payment_status'
    )

# Feedback Admin
@admin.register(feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'userid', 'work', 'feedbackdescription', 'rating', 'feedbackdate')
