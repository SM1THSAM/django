from django import forms 
from tasks.models import Task


class TaskForm(forms.Form):
    title = forms.CharField(max_length=250,label='task title')
    description = forms.CharField(widget=forms.Textarea,label ='task description')
    due_date = forms.DateField(widget=forms.SelectDateWidget,label = 'due date')
    assigned_to = forms.MultipleChoiceField(
        widget=forms.CheckboxSelectMultiple,
        choices=[],label='Asigned To'
        )
    
    def __init__(self,*args, **kwargs):
         employees = kwargs.pop("employee",[])
         super().__init__(*args,**kwargs)
         self.fields['assigned_to'].choices = [(emp.id , emp.name) for emp  in employees]


class StledFromMixin:
    default_classes = "border-2 border-gray-300 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500"
    #mixing to apply style to form fieled
    def apply_styled_widgets(self):
        for field_name,field in self.fields.items():
            if isinstance(field.widget,forms.TextInput):
                field.widget.attrs.update(
                    {                    
                        'class':self.default_classes,
                        'placeholder':f"Enter {field.label.lower()}"
                    }
                )
            elif isinstance(field.widget,forms.Textarea)  :
                field.widget.attrs.update(
                    {
                        'class':self.default_classes,
                        'placeholder':f"Enter {field.label.lower()}",
                         'rows':5
                    }
                )  
            elif isinstance(field.widget,forms.SelectDateWidget)  :
                field.widget.attrs.update(
                    {
                       'class':"border-2 border-gray-300 rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500"
                        
                        
                    }
                )  
            elif isinstance(field.widget,forms.CheckboxSelectMultiple)  :
                field.widget.attrs.update(
                    {
                        #'class':"space-y-2",
                        'class':"border-2 border-gray-300 rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500 p-3"

                    }
                )  
#django model form
# 
'''manual widdget'''
#  
class TaskModelForm(StledFromMixin,forms.ModelForm):
    class Meta:
        model = Task
        fields =['title','description','assinged_to','due_date']
        #exclude =['project']
        widgets = {
            'due_date': forms.SelectDateWidget(),
            'assinged_to':forms.CheckboxSelectMultiple
        }
    


        '''manual widdget'''

        # widgets ={
        #     'title':forms.TextInput(attrs={
        #         'class' : "border-2 border-gray-300 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500",
        #         'placeholder':"Enter task title"
        #     }),
        #     'description':forms.Textarea(attrs={
        #         'class' : "border-2 border-gray-300 w-full rounded-lg shadow-sm focus:border-rose-500 focus:ring-rose-500",
        #         'placeholder':"Enter task discription"
        #     }),
        #     'due_date': forms.SelectDateWidget(),
        #     'assinged_to':forms.CheckboxSelectMultiple
        # }
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.apply_styled_widgets()