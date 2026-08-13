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

      def get(self,request,pk):
           return self.retrieve(request,pk=pk)

      def patch(self,request,pk):
        return self.update(request,pk=pk)
      
      def partial_update(self,request,pk):
         return self.partial_update(request,pk=pk)
      
      def delete(self,request,pk):
        return self.destroy(request,pk=pk)
                 
                 
                 
           
    
