from django.db import models

class Tags(models.Model): 
    id      = models.BigAutoField(primary_key=True)
    name    = models.CharField(max_length=125, null=False, blank=False, unique=True)

    class Meta:
        db_table = "tags"

    def __str__(self):
        return self.name


class Books(models.Model):
    id          = models.BigAutoField(primary_key=True)
    title       = models.CharField(max_length=255, null=False, blank=False)
    description = models.TextField(blank=True, null=True)
    author      = models.CharField(max_length=125, null=False, blank=False)
    source      = models.CharField(max_length=500, blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    tags        = models.ManyToManyField(Tags, related_name="books", db_table="book_tag")

    class Meta:
        db_table = "books"

    def __str__(self):
        return self.title