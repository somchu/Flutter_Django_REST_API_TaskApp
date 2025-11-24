from rest_framework import serializers
from .models import Task

class TaskSerializer (serializers.ModelSerializer):
    task_type_code = serializers.CharField(source='task_type')
    task_type_label = serializers.CharField(
        source = 'get_task_type_display',
        read_only = True,
    )
# source='task_type' → แปลว่า field task_type_code ใน JSON ไป map ที่ field task_type ของ model 
# source='get_task_type_display' + read_only=True → label จะ generate จาก choices เอง ไม่ต้องให้ Flutter ส่งมา


    class Meta:
        model = Task
        fields = [
            'id','title','description','task_type_code',
            'task_type_label','due_date','is_done','create_at',
        ]