from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer


class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        ref_name = 'CustomUser'
        fields=['id','email','password','first_name',
                'last_name','address','phone_number']