from pydantic import BaseModel, Field, ConfigDict


class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=150)

    description: str | None = None

    price: int = Field(gt=0)

    category: str = Field(min_length=2, max_length=100)

    image: str | None = None

    stock: int = Field(default=0, ge=0)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)

    description: str | None = None

    price: int | None = Field(default=None, gt=0)

    category: str | None = Field(default=None, min_length=2, max_length=100)

    image: str | None = None

    stock: int | None = Field(default=None, ge=0)

    active: bool | None = None


class ProductResponse(ProductBase):
    id: int
    active: bool

    model_config = ConfigDict(from_attributes=True)