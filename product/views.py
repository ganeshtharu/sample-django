from rest_framework import mixins,generics
from rest_framework.permissions import IsAuthenticated
from .models import ProductItem
from .serializers import ProductSerializer

class ProductCreateView(mixins.CreateModelMixin,mixins.ListModelMixin,generics.GenericAPIView):
    queryset=ProductItem.objects.all()
    serializer_class=ProductSerializer
    permission_classes = [IsAuthenticated]
    def post(self,request):
        return self.create(request)

    def get(self,request):
        return self.list(request)


class ProductDetailsView(mixins.RetrieveModelMixin,mixins.DestroyModelMixin,mixins.UpdateModelMixin,generics.GenericAPIView):
      queryset=ProductItem.objects.all()
      serializer_class=ProductSerializer
      permission_classes = [IsAuthenticated]

      def get(self,request,id):
           return self.retrieve(request,id)

      def patch(self,request,id):
        return self.update(request,id)
      
      def partial_update(self,request,id):
         return self.partial_update(request,id)
      
      def delete(self,request,id):
        return self.destroy(request,id)
                 
                 
                 
           
    
