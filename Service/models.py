from django.db import models


# Create your models here.
class servicedetails(models.Model):
    servicename=models.CharField(max_length=100)
    servicetype=models.CharField(max_length=100)
    servicedescription=models.CharField(max_length=100)
    # servicecharges=models.CharField(max_length=100)
    servicecharges = models.IntegerField() 
    def __str__(self):
        return self.servicename



class userdetails(models.Model):
    userfullname=models.CharField(max_length=100)
    usergender=models.CharField(max_length=100)
    userdob=models.CharField(max_length=100)
    useraddress=models.CharField(max_length=100)
    useremail=models.CharField(max_length=100)
    usercontactnumber=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    def __str__(self):
        return self.userfullname




class assignworkersdetails(models.Model):
    workersname=models.CharField(max_length=100)
    workersdob=models.DateField()
    workersexperience=models.CharField(max_length=100)
    servicetype=models.CharField(max_length=100)
    location=models.CharField(max_length=100,default="")
    workerscontactnumber=models.CharField(max_length=100)
    serviceid=models.ForeignKey(servicedetails,on_delete=models.CASCADE)
    def __str__(self):
        return self.workersname


class userservicerequest(models.Model):
    serviceid = models.ForeignKey(servicedetails, on_delete=models.CASCADE)
    userid = models.ForeignKey(userdetails, on_delete=models.CASCADE)
    requestdate = models.CharField(max_length=100)
    requeststatus = models.CharField(max_length=100)
    wid = models.ForeignKey(assignworkersdetails, on_delete=models.CASCADE)

    # ✅ New Fields for Visit Scheduling
    visit_date = models.DateField(null=True, blank=True)
    visit_time = models.TimeField(null=True, blank=True)
    visit_address = models.TextField(blank=True, null=True)
    visit_status = models.CharField(
        max_length=50,
        choices=[
            ('Scheduled', 'Scheduled'),
            ('Completed', 'Completed'),
            ('Cancelled', 'Cancelled'),
            ('Pending', 'Pending')
        ],
        default='Pending'
    )

    @property
    def useraddress(self):
        return self.userid.useraddress

    @property
    def usercontactnumber(self):
        return self.userid.usercontactnumber



class assignworktable(models.Model):
    servicerequestid=models.ForeignKey(userservicerequest,on_delete=models.CASCADE)
    assignstatus=models.CharField(max_length=100)
    workdescription=models.CharField(max_length=100)
    totalamount=models.CharField(max_length=100)
    completeddate=models.CharField(max_length=100)
     # New fields
    workphoto = models.ImageField(upload_to='work_photos/', null=True, blank=True)  # Upload work completion photo
    workdoneby = models.CharField(max_length=100)  # e.g., worker name or ID
    remarks = models.TextField(blank=True, null=True)  # Optional additional notes or remarks
    payment_status = models.CharField(max_length=20, default='Pending')

    

    def __str__(self):
        return f"Work on request {self.servicerequestid.id} - Status: {self.assignstatus}"
    

class feedback(models.Model):
    userid=models.ForeignKey(userdetails,on_delete=models.CASCADE)
    work = models.ForeignKey(assignworktable, on_delete=models.CASCADE)  # Link to completed work
    feedbackdescription=models.CharField(max_length=100)
   
    feedbackdate=models.CharField(max_length=100)
    rating = models.IntegerField(default=5)

